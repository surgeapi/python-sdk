# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime

from .._models import BaseModel

__all__ = ["BlockedContact"]


class BlockedContact(BaseModel):
    """An account-level block on incoming communication from a phone number."""

    id: str
    """Unique identifier for the block."""

    created_at: datetime
    """When the block was created."""

    phone_number: str
    """The blocked phone number in E.164 format."""

    reason: Optional[str] = None
    """An optional explanation for the block."""
