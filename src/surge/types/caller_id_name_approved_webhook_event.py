# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["CallerIDNameApprovedWebhookEvent", "Data"]


class Data(BaseModel):
    """The data associated with the event"""

    id: str
    """The caller ID name registration ID"""

    display_name: str
    """The registered caller ID name"""

    status: Literal["approved"]
    """The registration status. Always `approved` for this event."""


class CallerIDNameApprovedWebhookEvent(BaseModel):
    account_id: str
    """The ID of the account in which this event occurred"""

    data: Data
    """The data associated with the event"""

    timestamp: datetime
    """The timestamp when this event occurred, in ISO8601 format"""

    type: Literal["caller_id_name.approved"]
    """The type of the event. Always `caller_id_name.approved` for this event."""
