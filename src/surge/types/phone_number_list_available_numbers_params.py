# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, TypedDict

__all__ = ["PhoneNumberListAvailableNumbersParams"]


class PhoneNumberListAvailableNumbersParams(TypedDict, total=False):
    after: str
    """Cursor for forward pagination. Use the next_cursor from a previous response."""

    area_code: str
    """Filter by 3-digit area code for US and Canadian numbers."""

    before: str
    """Cursor for backward pagination.

    Use the previous_cursor from a previous response.
    """

    country: Literal["US", "CA", "AU"]
    """ISO country code to search in."""

    type: Literal["local", "toll_free", "mobile"]
    """Number type to search for.

    For US and Canada, specify local or toll_free, or supply an area code to infer
    the type. Defaults to mobile for AU.
    """
