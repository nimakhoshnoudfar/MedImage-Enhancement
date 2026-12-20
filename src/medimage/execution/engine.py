"""Policy-enforcing execution orchestrator."""

from typing import Any

from medimage.core.contracts import (
    Algorithm,
    DataClassification,
    JobContext,
    Provider,
)
from medimage.core.privacy import ensure_execution_allowed


class ExecutionEngine:
    """Run algorithms only after checking backend capabilities and data policy."""

    def __init__(self, provider: Provider) -> None:
        self.provider = provider

    def run(
        self,
        algorithm: Algorithm,
        image: Any,
        context: JobContext,
        classification: DataClassification,
    ) -> Any:
        ensure_execution_allowed(classification, self.provider.capabilities)
        return self.provider.run(algorithm, image, context)
