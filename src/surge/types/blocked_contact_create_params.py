# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, TypedDict

__all__ = ["BlockedContactCreateParams"]


class BlockedContactCreateParams(TypedDict, total=False):
    phone_number: Required[str]
    """The phone number to block. Stored in normalized E.164 format."""

    reason: Optional[str]
    """An optional explanation for the block."""
