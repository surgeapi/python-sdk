# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["AccountUsage", "LineItem"]


class LineItem(BaseModel):
    category: Literal[
        "sms",
        "mms",
        "secure_messages",
        "voice",
        "phone_numbers",
        "number_lookups",
        "recording",
        "campaigns",
        "registrations",
        "verifications",
    ]
    """Billing category for the line."""

    count: int
    """Number of units in the window."""

    item: str
    """Description of the line."""

    total_price: str
    """Formatted USD total for the line, such as "$1.25"."""

    unit: Literal["segment", "message", "minute", "phone_number", "lookup", "campaign", "brand", "verification", "fee"]
    """Unit represented by count."""

    unit_price: str
    """Formatted USD price for one unit, such as "$0.0079"."""


class AccountUsage(BaseModel):
    """Priced usage for an account over a requested window."""

    end_time: datetime
    """Exclusive end of the window, in UTC."""

    line_items: List[LineItem]

    start_time: datetime
    """Inclusive start of the window, in UTC."""

    total: str
    """Formatted USD total, such as "$1.25"."""
