"""Provider-neutral contracts used by the execution engine."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from typing import Any, Protocol


class DataClassification(StrEnum):
    """Data categories used by the execution privacy gate."""

    UNKNOWN = "unknown"
    IDENTIFIABLE = "identifiable"
    DE_IDENTIFIED = "de_identified"
    PUBLIC = "public"
    SYNTHETIC = "synthetic"


@dataclass(frozen=True, slots=True)
class JobContext:
    """Non-identifying context passed to an algorithm."""

    job_id: str
    parameters: dict[str, Any]


@dataclass(frozen=True, slots=True)
class ProviderCapabilities:
    """Declared execution capabilities for a provider."""

    cpu: bool
    gpu: bool = False
    remote: bool = False
    provider_name: str = "unspecified"


class Algorithm(Protocol):
    """Minimal interface implemented by processing algorithms."""

    name: str
    version: str

    def execute(self, image: Any, context: JobContext) -> Any:
        """Process an image and return the resulting image."""


class Provider(Protocol):
    """Execution backend contract."""

    @property
    def capabilities(self) -> ProviderCapabilities:
        """Return the backend's declared capabilities."""

    def run(self, algorithm: Algorithm, image: Any, context: JobContext) -> Any:
        """Execute an algorithm using this backend."""
