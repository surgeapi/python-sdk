# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional

import httpx

from ..types import blocked_contact_list_params, blocked_contact_create_params
from .._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from .._utils import path_template, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..pagination import SyncCursor, AsyncCursor
from .._base_client import AsyncPaginator, make_request_options
from ..types.blocked_contact import BlockedContact

__all__ = ["BlockedContactsResource", "AsyncBlockedContactsResource"]


class BlockedContactsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> BlockedContactsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/surgeapi/python-sdk#accessing-raw-response-data-eg-headers
        """
        return BlockedContactsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> BlockedContactsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/surgeapi/python-sdk#with_streaming_response
        """
        return BlockedContactsResourceWithStreamingResponse(self)

    def create(
        self,
        account_id: str,
        *,
        phone_number: str,
        reason: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BlockedContact:
        """
        Blocks incoming calls handled by Surge and incoming SMS/MMS from a phone number
        across the account. Direct SIP-trunk and AI-agent SIP calls are not currently
        filtered. Phone numbers are normalized to E.164. Short codes and alphanumeric
        sender IDs are not supported.

        Blocks are independent of regular contacts and outbound messaging consent.
        Repeated requests return the existing block without changing its reason or
        creation time.

        Blocked messages do not trigger ordinary inbox activity or message.received
        webhooks. They retain a metadata-only receipt and count toward normal inbound
        messaging usage. Consent keywords such as STOP and START still update messaging
        consent and retain their keyword replies and contact.opted_in/contact.opted_out
        webhooks.

        Blocked calls remain in call history and emit call.ended with status blocked and
        duration zero. These calls contribute zero billable minutes.

        Args:
          phone_number: The phone number to block. Stored in normalized E.164 format.

          reason: An optional explanation for the block.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return self._post(
            path_template("/accounts/{account_id}/blocked_contacts", account_id=account_id),
            body=maybe_transform(
                {
                    "phone_number": phone_number,
                    "reason": reason,
                },
                blocked_contact_create_params.BlockedContactCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=BlockedContact,
        )

    def list(
        self,
        account_id: str,
        *,
        after: str | Omit = omit,
        before: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncCursor[BlockedContact]:
        """
        Lists the account's blocked contacts, newest first, with cursor-based
        pagination.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return self._get_api_list(
            path_template("/accounts/{account_id}/blocked_contacts", account_id=account_id),
            page=SyncCursor[BlockedContact],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "after": after,
                        "before": before,
                    },
                    blocked_contact_list_params.BlockedContactListParams,
                ),
            ),
            model=BlockedContact,
        )

    def delete(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BlockedContact:
        """
        Removes the block without changing contacts, message history, or messaging
        consent.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._delete(
            path_template("/blocked_contacts/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=BlockedContact,
        )


class AsyncBlockedContactsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncBlockedContactsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/surgeapi/python-sdk#accessing-raw-response-data-eg-headers
        """
        return AsyncBlockedContactsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncBlockedContactsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/surgeapi/python-sdk#with_streaming_response
        """
        return AsyncBlockedContactsResourceWithStreamingResponse(self)

    async def create(
        self,
        account_id: str,
        *,
        phone_number: str,
        reason: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BlockedContact:
        """
        Blocks incoming calls handled by Surge and incoming SMS/MMS from a phone number
        across the account. Direct SIP-trunk and AI-agent SIP calls are not currently
        filtered. Phone numbers are normalized to E.164. Short codes and alphanumeric
        sender IDs are not supported.

        Blocks are independent of regular contacts and outbound messaging consent.
        Repeated requests return the existing block without changing its reason or
        creation time.

        Blocked messages do not trigger ordinary inbox activity or message.received
        webhooks. They retain a metadata-only receipt and count toward normal inbound
        messaging usage. Consent keywords such as STOP and START still update messaging
        consent and retain their keyword replies and contact.opted_in/contact.opted_out
        webhooks.

        Blocked calls remain in call history and emit call.ended with status blocked and
        duration zero. These calls contribute zero billable minutes.

        Args:
          phone_number: The phone number to block. Stored in normalized E.164 format.

          reason: An optional explanation for the block.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return await self._post(
            path_template("/accounts/{account_id}/blocked_contacts", account_id=account_id),
            body=await async_maybe_transform(
                {
                    "phone_number": phone_number,
                    "reason": reason,
                },
                blocked_contact_create_params.BlockedContactCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=BlockedContact,
        )

    def list(
        self,
        account_id: str,
        *,
        after: str | Omit = omit,
        before: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[BlockedContact, AsyncCursor[BlockedContact]]:
        """
        Lists the account's blocked contacts, newest first, with cursor-based
        pagination.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_id:
            raise ValueError(f"Expected a non-empty value for `account_id` but received {account_id!r}")
        return self._get_api_list(
            path_template("/accounts/{account_id}/blocked_contacts", account_id=account_id),
            page=AsyncCursor[BlockedContact],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "after": after,
                        "before": before,
                    },
                    blocked_contact_list_params.BlockedContactListParams,
                ),
            ),
            model=BlockedContact,
        )

    async def delete(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BlockedContact:
        """
        Removes the block without changing contacts, message history, or messaging
        consent.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._delete(
            path_template("/blocked_contacts/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=BlockedContact,
        )


class BlockedContactsResourceWithRawResponse:
    def __init__(self, blocked_contacts: BlockedContactsResource) -> None:
        self._blocked_contacts = blocked_contacts

        self.create = to_raw_response_wrapper(
            blocked_contacts.create,
        )
        self.list = to_raw_response_wrapper(
            blocked_contacts.list,
        )
        self.delete = to_raw_response_wrapper(
            blocked_contacts.delete,
        )


class AsyncBlockedContactsResourceWithRawResponse:
    def __init__(self, blocked_contacts: AsyncBlockedContactsResource) -> None:
        self._blocked_contacts = blocked_contacts

        self.create = async_to_raw_response_wrapper(
            blocked_contacts.create,
        )
        self.list = async_to_raw_response_wrapper(
            blocked_contacts.list,
        )
        self.delete = async_to_raw_response_wrapper(
            blocked_contacts.delete,
        )


class BlockedContactsResourceWithStreamingResponse:
    def __init__(self, blocked_contacts: BlockedContactsResource) -> None:
        self._blocked_contacts = blocked_contacts

        self.create = to_streamed_response_wrapper(
            blocked_contacts.create,
        )
        self.list = to_streamed_response_wrapper(
            blocked_contacts.list,
        )
        self.delete = to_streamed_response_wrapper(
            blocked_contacts.delete,
        )


class AsyncBlockedContactsResourceWithStreamingResponse:
    def __init__(self, blocked_contacts: AsyncBlockedContactsResource) -> None:
        self._blocked_contacts = blocked_contacts

        self.create = async_to_streamed_response_wrapper(
            blocked_contacts.create,
        )
        self.list = async_to_streamed_response_wrapper(
            blocked_contacts.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            blocked_contacts.delete,
        )
