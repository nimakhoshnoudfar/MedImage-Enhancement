"""Local job store with atomic manifest and checkpoint writes."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import UTC, datetime
from enum import StrEnum
from pathlib import Path

import json
import os
import re
import uuid


_JOB_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.-]{0,79}$")


class JobStatus(StrEnum):
    QUEUED = "queued"
    RUNNING = "running"
    INTERRUPTED = "interrupted"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


class InvalidJobTransition(ValueError):
    """Raised when a job lifecycle transition is not permitted."""


@dataclass(frozen=True, slots=True)
class JobRecord:
    job_id: str
    status: JobStatus
    created_at: str
    updated_at: str


_ALLOWED_TRANSITIONS = {
    JobStatus.QUEUED: {JobStatus.RUNNING, JobStatus.CANCELLED},
    JobStatus.RUNNING: {
        JobStatus.INTERRUPTED, JobStatus.COMPLETED, JobStatus.FAILED, JobStatus.CANCELLED
    },
    JobStatus.INTERRUPTED: {JobStatus.QUEUED, JobStatus.CANCELLED},
    JobStatus.FAILED: set(),
    JobStatus.COMPLETED: set(),
    JobStatus.CANCELLED: set(),
}


class JobStore:
    """Persist job state and opaque checkpoints in a local directory.

    Image pixels and patient metadata are intentionally not stored in manifests.
    Callers must keep job identifiers non-identifying.
    """

    def __init__(self, root: str | Path) -> None:
        self.root = Path(root).expanduser().resolve()
        self.root.mkdir(parents=True, exist_ok=True)

    def create(self, job_id: str) -> JobRecord:
        self._validate_job_id(job_id)
        now = self._now()
        record = JobRecord(job_id, JobStatus.QUEUED, now, now)
        path = self._manifest_path(job_id)
        if path.exists():
            raise FileExistsError(f"Job already exists: {job_id}")
        self._atomic_write(path, json.dumps(self._serialize(record), indent=2).encode())
        return record

    def get(self, job_id: str) -> JobRecord:
        payload = json.loads(self._manifest_path(job_id).read_text(encoding="utf-8"))
        return JobRecord(
            job_id=payload["job_id"],
            status=JobStatus(payload["status"]),
            created_at=payload["created_at"],
            updated_at=payload["updated_at"],
        )

    def transition(self, job_id: str, new_status: JobStatus) -> JobRecord:
        current = self.get(job_id)
        if new_status not in _ALLOWED_TRANSITIONS[current.status]:
            raise InvalidJobTransition(
                f"Cannot transition job from {current.status.value} to {new_status.value}."
            )
        updated = JobRecord(
            job_id=current.job_id,
            status=new_status,
            created_at=current.created_at,
            updated_at=self._now(),
        )
        self._atomic_write(
            self._manifest_path(job_id),
            json.dumps(self._serialize(updated), indent=2).encode(),
        )
        return updated

    def write_checkpoint(self, job_id: str, payload: bytes) -> Path:
        self.get(job_id)
        path = self._checkpoint_path(job_id)
        self._atomic_write(path, payload)
        return path

    def read_checkpoint(self, job_id: str) -> bytes:
        self.get(job_id)
        return self._checkpoint_path(job_id).read_bytes()

    def has_checkpoint(self, job_id: str) -> bool:
        self.get(job_id)
        return self._checkpoint_path(job_id).is_file()

    def _manifest_path(self, job_id: str) -> Path:
        self._validate_job_id(job_id)
        return self.root / f"{job_id}.json"

    def _checkpoint_path(self, job_id: str) -> Path:
        self._validate_job_id(job_id)
        return self.root / f"{job_id}.checkpoint"

    @staticmethod
    def _validate_job_id(job_id: str) -> None:
        if not _JOB_ID.fullmatch(job_id):
            raise ValueError("job_id must be 1-80 safe ASCII letters, digits, '.', '_' or '-'.")

    @staticmethod
    def _now() -> str:
        return datetime.now(UTC).isoformat()

    @staticmethod
    def _serialize(record: JobRecord) -> dict[str, str]:
        data = asdict(record)
        data["status"] = record.status.value
        return data

    @staticmethod
    def _atomic_write(path: Path, payload: bytes) -> None:
        temporary = path.with_name(f".{path.name}.{uuid.uuid4().hex}.tmp")
        try:
            with temporary.open("xb") as stream:
                stream.write(payload)
                stream.flush()
                os.fsync(stream.fileno())
            os.replace(temporary, path)
        finally:
            temporary.unlink(missing_ok=True)
