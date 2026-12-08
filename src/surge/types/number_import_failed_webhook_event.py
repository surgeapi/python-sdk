# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["NumberImportFailedWebhookEvent", "Data"]


class Data(BaseModel):
    """The data associated with the event"""

    id: str
    """The unique identifier for the import request"""

    failure_reason: str
    """The customer-visible reason the import could not be completed"""

    phone_numbers: List[str]
    """The E.164 phone numbers in the import request"""


class NumberImportFailedWebhookEvent(BaseModel):
    account_id: str
    """The ID of the account in which this event occurred"""

    data: Data
    """The data associated with the event"""

    timestamp: datetime
    """The timestamp when this event occurred, in ISO8601 format"""

    type: Literal["number_import.failed"]
    """The type of the event. Always `number_import.failed` for this event."""
