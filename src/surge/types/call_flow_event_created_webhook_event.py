# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, Union, Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["CallFlowEventCreatedWebhookEvent", "Data", "DataCall", "DataCallContact", "DataCallFlow", "DataInputs"]


class DataCallContact(BaseModel):
    id: str

    email: Optional[str] = None

    first_name: Optional[str] = None

    last_name: Optional[str] = None

    metadata: Dict[str, object]

    phone_number: str


class DataCall(BaseModel):
    """The inbound call that reached the node"""

    id: str
    """The unique identifier for the call"""

    contact: DataCallContact

    from_: Optional[str] = FieldInfo(alias="from", default=None)
    """The caller's E.164 number"""

    initiated_at: datetime

    phone_number_id: Optional[str] = None
    """The Surge phone number ID"""

    to: Optional[str] = None
    """The Surge number called"""


class DataCallFlow(BaseModel):
    """The published call flow version used for this call"""

    id: str
    """The call flow ID"""

    version: int


class DataInputs(BaseModel):
    digits: Optional[str] = None
    """Digits entered by the caller"""

    option: Optional[str] = None
    """Matched option key"""

    speech: Optional[str] = None
    """Recognized speech"""


class Data(BaseModel):
    """The data associated with the event"""

    call: DataCall
    """The inbound call that reached the node"""

    call_flow: DataCallFlow
    """The published call flow version used for this call"""

    inputs: Dict[str, DataInputs]
    """The latest matched gather result for each IVR node, keyed by node ID"""

    metadata: Dict[str, Union[str, float, bool, None]]
    """Metadata configured on the node, or an empty object"""

    name: str
    """The event name configured on the node"""


class CallFlowEventCreatedWebhookEvent(BaseModel):
    account_id: str
    """The ID of the account in which this event occurred"""

    data: Data
    """The data associated with the event"""

    timestamp: datetime
    """The timestamp when this event occurred, in ISO8601 format"""

    type: Literal["call_flow_event.created"]
    """The type of the event. Always `call_flow_event.created` for this event."""
