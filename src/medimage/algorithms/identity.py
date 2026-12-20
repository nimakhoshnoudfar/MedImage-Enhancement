"""Deterministic pass-through fixture for validating the pipeline.

This is an infrastructure test fixture, not an image-enhancement method.
"""

from typing import Any

from medimage.core.contracts import JobContext


class IdentityAlgorithm:
    """Return the input unchanged to verify execution and data-flow contracts."""

    name = "identity"
    version = "1.0.0"

    def execute(self, image: Any, context: JobContext) -> Any:
        del context
        return image
