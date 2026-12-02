# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["PhoneNumberAttachedToCampaignWebhookEvent", "Data", "DataCampaign"]


class DataCampaign(BaseModel):
    """Campaign attachment details for a domestic local phone number"""

    id: str
    """The unique identifier of the campaign this phone number is attached to"""

    attachment_status: Literal["attached", "attachment_pending", "detached", "detachment_pending"]
    """The current campaign attachment status for this phone number."""


class Data(BaseModel):
    """The data associated with the event"""

    id: str
    """The unique identifier for the phone number"""

    campaign: Optional[DataCampaign] = None
    """Campaign attachment details for a domestic local phone number"""

    campaign_id: str
    """Deprecated.

    The unique identifier of the campaign this phone number is attached to
    """

    metadata: Dict[str, str]
    """Set of key-value pairs that will be stored with the object."""

    name: Optional[str] = None
    """A human-readable name for the phone number"""

    number: str
    """
    The sender address: an E.164 phone number, a short code, or an alphanumeric
    sender ID.
    """

    type: Literal["alphanumeric", "local", "short_code", "toll_free"]
    """Whether the phone number is alphanumeric, local, short code, or toll-free"""


class PhoneNumberAttachedToCampaignWebhookEvent(BaseModel):
    account_id: str
    """The ID of the account in which this event occurred"""

    data: Data
    """The data associated with the event"""

    timestamp: datetime
    """The timestamp when this event occurred, in ISO8601 format"""

    type: Literal["phone_number.attached_to_campaign"]
    """The type of the event.

    Always `phone_number.attached_to_campaign` for this event.
    """
