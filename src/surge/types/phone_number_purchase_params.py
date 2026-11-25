# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict
from typing_extensions import Literal, TypedDict

__all__ = ["PhoneNumberPurchaseParams"]


class PhoneNumberPurchaseParams(TypedDict, total=False):
    area_code: str
    """The desired area code for this phone number.

    If provided without type, the type will be inferred.
    """

    country: Literal["US", "CA", "AU"]
    """ISO country code for inventory.

    AU requires an approved Australia registration and searches mobile numbers only.
    """

    latitude: float
    """Latitude to search for nearby phone numbers.

    Must be used with longitude. If provided without type, type will be inferred as
    'local'.
    """

    longitude: float
    """Longitude to search for nearby phone numbers.

    Must be used with latitude. If provided without type, type will be inferred as
    'local'.
    """

    metadata: Dict[str, str]
    """Set of key-value pairs that will be stored with the object."""

    name: str
    """A human-readable name for the phone number.

    If not provided, defaults to the formatted phone number.
    """

    phone_number: str
    """The exact phone number to purchase in E.164 format.

    When provided, all other search parameters are ignored.
    """

    type: Literal["local", "toll_free", "mobile"]
    """Number type to search for.

    Defaults to mobile for AU. For US and Canada, the type can be inferred from
    area_code or latitude and longitude.
    """
