# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["PhoneNumberListAvailableNumbersResponse"]


class PhoneNumberListAvailableNumbersResponse(BaseModel):
    """A phone number available for purchase from Surge inventory"""

    country: Literal["US", "CA", "AU"]
    """ISO country code for the phone number"""

    number: str
    """The phone number in E.164 format"""

    type: Literal["local", "toll_free", "mobile"]
    """The inventory type of the available phone number.

    Purchased Australian mobile numbers use the local type.
    """
