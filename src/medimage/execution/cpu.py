"""Reference CPU execution backend."""

from typing import Any

from medimage.core.contracts import Algorithm, JobContext, ProviderCapabilities


class CPUProvider:
    """Local backend; requires no GPU or cloud credentials."""

    @property
    def capabilities(self) -> ProviderCapabilities:
        return ProviderCapabilities(
            cpu=True, gpu=False, remote=False, provider_name="local-cpu"
        )

    def run(self, algorithm: Algorithm, image: Any, context: JobContext) -> Any:
        return algorithm.execute(image, context)
