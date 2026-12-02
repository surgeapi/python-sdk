# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Optional
from datetime import datetime
from typing_extensions import Literal

from .contact import Contact
from .._models import BaseModel

__all__ = ["Message", "Attachment", "Conversation", "ConversationPhoneNumber"]


class Attachment(BaseModel):
    """An Attachment is a file that can be sent with a message."""

    id: Optional[str] = None
    """Unique identifier for the object."""

    type: Optional[Literal["file", "image", "link", "contact", "video"]] = None
    """The type of attachment."""

    url: Optional[str] = None
    """The URL of the attachment."""


class ConversationPhoneNumber(BaseModel):
    """This is the phone number tied to the Surge account."""

    id: str
    """Unique identifier for the phone number"""

    metadata: Dict[str, str]
    """Set of key-value pairs that will be stored with the object."""

    name: Optional[str] = None
    """A human-readable name for the phone number"""

    number: str
    """
    The sender address: an E.164 phone number, a short code, or an alphanumeric
    sender ID.
    """

    type: Literal["alphanumeric", "demo", "local", "short_code", "toll_free"]
    """Whether the phone number is alphanumeric, demo, local, short code, or toll-free"""


class Conversation(BaseModel):
    """A conversation with a Contact"""

    id: str
    """Unique identifier for the object."""

    contact: Contact
    """A contact who has consented to receive messages"""

    phone_number: Optional[ConversationPhoneNumber] = None
    """This is the phone number tied to the Surge account."""


class Message(BaseModel):
    """A Message is a communication sent to a Contact."""

    created_at: Optional[datetime] = None
    """When the message was added to the conversation, in ISO8601 UTC format.

    Null for scheduled messages until they are created. For imported messages, this
    is the original creation time.
    """

    id: Optional[str] = None
    """Unique identifier for the object."""

    attachments: Optional[List[Attachment]] = None

    blast_id: Optional[str] = None
    """The ID of the blast this message belongs to, if any.

    This can be used to attribute messages back to a specific blast.
    """

    body: Optional[str] = None
    """The message body."""

    conversation: Optional[Conversation] = None
    """A conversation with a Contact"""

    failure_reason: Optional[str] = None
    """The reason the message failed, or null if no failure reason is set."""

    metadata: Optional[Dict[str, str]] = None
    """Set of key-value pairs that will be stored with the object."""

    status: Optional[Literal["pending", "received", "sent", "delivered", "failed"]] = None
    """The current status of the message."""
