# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Optional
from typing_extensions import TypedDict

__all__ = ["PhoneNumberUpdateParams"]


class PhoneNumberUpdateParams(TypedDict, total=False):
    caller_id_name_id: Optional[str]
    """The outbound caller ID name registration ID (`cin_...`) from the same account.

    Use null to clear the assignment. Assignment requires an eligible US local
    number that is active, fully provisioned, and unreleased.
    """

    campaign_id: str
    """Campaign ID to attach this number to (`cpn_...`)."""

    metadata: Dict[str, str]
    """Set of key-value pairs that will be stored with the object."""

    name: str
    """A human-readable name for the phone number."""
