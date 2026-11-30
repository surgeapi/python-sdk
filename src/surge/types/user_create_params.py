# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Optional
from typing_extensions import Required, TypedDict

__all__ = ["UserCreateParams"]


class UserCreateParams(TypedDict, total=False):
    first_name: Required[str]
    """The user's first name."""

    last_name: str
    """The user's last name."""

    metadata: Dict[str, str]
    """Set of key-value pairs that will be stored with the object."""

    photo_url: Optional[str]
    """HTTPS URL on port 443 with a public host and no credentials.

    Set to null to clear the user's avatar.
    """
