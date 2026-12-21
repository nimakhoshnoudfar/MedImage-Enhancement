from pathlib import Path

import pytest

from medimage.algorithms import IdentityAlgorithm
from medimage.core.contracts import DataClassification, JobContext, ProviderCapabilities
from medimage.core.privacy import PrivacyError, ensure_execution_allowed
from medimage.execution import CPUProvider, ExecutionEngine
from medimage.jobs import InvalidJobTransition, JobStatus, JobStore


class RemoteTestProvider:
    @property
    def capabilities(self):
        return ProviderCapabilities(cpu=True, remote=True, provider_name="test-remote")

    def run(self, algorithm, image, context):
        return algorithm.execute(image, context)


def test_cpu_provider_executes_algorithm_without_gpu() -> None:
    provider = CPUProvider()
    image = [[1, 2], [3, 4]]
    result = ExecutionEngine(provider).run(
        IdentityAlgorithm(), image, JobContext("test-001", {}), DataClassification.IDENTIFIABLE
    )
    assert result == image
    assert provider.capabilities.cpu is True
    assert provider.capabilities.gpu is False
    assert provider.capabilities.remote is False


@pytest.mark.parametrize(
    "classification",
    [DataClassification.UNKNOWN, DataClassification.IDENTIFIABLE, DataClassification.DE_IDENTIFIED],
)
def test_remote_provider_rejects_sensitive_or_uncertain_data(classification) -> None:
    remote = ProviderCapabilities(cpu=True, remote=True, provider_name="test-remote")
    with pytest.raises(PrivacyError):
        ensure_execution_allowed(classification, remote)


@pytest.mark.parametrize(
    "classification", [DataClassification.PUBLIC, DataClassification.SYNTHETIC]
)
def test_remote_provider_allows_public_or_synthetic_data(classification) -> None:
    remote = ProviderCapabilities(cpu=True, remote=True)
    ensure_execution_allowed(classification, remote)


def test_execution_engine_blocks_identifiable_data_before_remote_provider_runs() -> None:
    engine = ExecutionEngine(RemoteTestProvider())
    with pytest.raises(PrivacyError):
        engine.run(
            IdentityAlgorithm(), [[1]], JobContext("remote-001", {}),
            DataClassification.IDENTIFIABLE,
        )


def test_local_provider_allows_identifiable_data_without_upload() -> None:
    local = CPUProvider()
    ensure_execution_allowed(DataClassification.IDENTIFIABLE, local.capabilities)


def test_job_store_lifecycle_and_checkpoint(tmp_path: Path) -> None:
    store = JobStore(tmp_path / "jobs")
    record = store.create("job-001")
    assert record.status is JobStatus.QUEUED

    store.transition("job-001", JobStatus.RUNNING)
    store.write_checkpoint("job-001", b"checkpoint-v1")
    assert store.has_checkpoint("job-001")
    assert store.read_checkpoint("job-001") == b"checkpoint-v1"

    store.transition("job-001", JobStatus.INTERRUPTED)
    store.transition("job-001", JobStatus.QUEUED)
    store.transition("job-001", JobStatus.RUNNING)
    completed = store.transition("job-001", JobStatus.COMPLETED)
    assert completed.status is JobStatus.COMPLETED


def test_job_store_rejects_invalid_transitions_and_path_traversal(tmp_path: Path) -> None:
    store = JobStore(tmp_path / "jobs")
    store.create("safe-job")
    with pytest.raises(InvalidJobTransition):
        store.transition("safe-job", JobStatus.COMPLETED)
    with pytest.raises(ValueError):
        store.create("../outside")
