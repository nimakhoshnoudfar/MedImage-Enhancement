"""Privacy policy enforcement for local and remote execution."""

from medimage.core.contracts import DataClassification, ProviderCapabilities


class PrivacyError(PermissionError):
    """Raised when a job's data classification is not allowed on a backend."""


_PUBLIC_REMOTE_CLASSES = {
    DataClassification.PUBLIC,
    DataClassification.SYNTHETIC,
}


def ensure_execution_allowed(
    classification: DataClassification,
    capabilities: ProviderCapabilities,
) -> None:
    """Reject sensitive or uncertain data on remote execution backends.

    Remote backends are deliberately restricted to public and synthetic data.
    De-identified data is not automatically considered safe for public cloud use.
    """
    if capabilities.remote and classification not in _PUBLIC_REMOTE_CLASSES:
        raise PrivacyError(
            "Remote execution is permitted only for data classified as public or synthetic. "
            "Keep identifiable, de-identified, and unknown data in an approved local or "
            "institution-controlled environment."
        )
