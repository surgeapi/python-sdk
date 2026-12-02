# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from surge import Surge, AsyncSurge
from surge.types import BlockedContact
from tests.utils import assert_matches_type
from surge.pagination import SyncCursor, AsyncCursor

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestBlockedContacts:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Surge) -> None:
        blocked_contact = client.blocked_contacts.create(
            account_id="account_id",
            phone_number="+18015551234",
        )
        assert_matches_type(BlockedContact, blocked_contact, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Surge) -> None:
        blocked_contact = client.blocked_contacts.create(
            account_id="account_id",
            phone_number="+18015551234",
            reason="reason",
        )
        assert_matches_type(BlockedContact, blocked_contact, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Surge) -> None:

        response = client.blocked_contacts.with_raw_response.create(
            account_id="account_id",
            phone_number="+18015551234",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        blocked_contact = response.parse()
        assert_matches_type(BlockedContact, blocked_contact, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Surge) -> None:
        with client.blocked_contacts.with_streaming_response.create(
            account_id="account_id",
            phone_number="+18015551234",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            blocked_contact = response.parse()
            assert_matches_type(BlockedContact, blocked_contact, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_create(self, client: Surge) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.blocked_contacts.with_raw_response.create(
                account_id="",
                phone_number="+18015551234",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Surge) -> None:
        blocked_contact = client.blocked_contacts.list(
            account_id="account_id",
        )
        assert_matches_type(SyncCursor[BlockedContact], blocked_contact, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Surge) -> None:
        blocked_contact = client.blocked_contacts.list(
            account_id="account_id",
            after="after",
            before="before",
        )
        assert_matches_type(SyncCursor[BlockedContact], blocked_contact, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Surge) -> None:

        response = client.blocked_contacts.with_raw_response.list(
            account_id="account_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        blocked_contact = response.parse()
        assert_matches_type(SyncCursor[BlockedContact], blocked_contact, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Surge) -> None:
        with client.blocked_contacts.with_streaming_response.list(
            account_id="account_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            blocked_contact = response.parse()
            assert_matches_type(SyncCursor[BlockedContact], blocked_contact, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_list(self, client: Surge) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.blocked_contacts.with_raw_response.list(
                account_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: Surge) -> None:
        blocked_contact = client.blocked_contacts.delete(
            "id",
        )
        assert_matches_type(BlockedContact, blocked_contact, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: Surge) -> None:

        response = client.blocked_contacts.with_raw_response.delete(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        blocked_contact = response.parse()
        assert_matches_type(BlockedContact, blocked_contact, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: Surge) -> None:
        with client.blocked_contacts.with_streaming_response.delete(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            blocked_contact = response.parse()
            assert_matches_type(BlockedContact, blocked_contact, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: Surge) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.blocked_contacts.with_raw_response.delete(
                "",
            )


class TestAsyncBlockedContacts:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncSurge) -> None:
        blocked_contact = await async_client.blocked_contacts.create(
            account_id="account_id",
            phone_number="+18015551234",
        )
        assert_matches_type(BlockedContact, blocked_contact, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncSurge) -> None:
        blocked_contact = await async_client.blocked_contacts.create(
            account_id="account_id",
            phone_number="+18015551234",
            reason="reason",
        )
        assert_matches_type(BlockedContact, blocked_contact, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncSurge) -> None:

        response = await async_client.blocked_contacts.with_raw_response.create(
            account_id="account_id",
            phone_number="+18015551234",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        blocked_contact = await response.parse()
        assert_matches_type(BlockedContact, blocked_contact, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncSurge) -> None:
        async with async_client.blocked_contacts.with_streaming_response.create(
            account_id="account_id",
            phone_number="+18015551234",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            blocked_contact = await response.parse()
            assert_matches_type(BlockedContact, blocked_contact, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_create(self, async_client: AsyncSurge) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.blocked_contacts.with_raw_response.create(
                account_id="",
                phone_number="+18015551234",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncSurge) -> None:
        blocked_contact = await async_client.blocked_contacts.list(
            account_id="account_id",
        )
        assert_matches_type(AsyncCursor[BlockedContact], blocked_contact, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncSurge) -> None:
        blocked_contact = await async_client.blocked_contacts.list(
            account_id="account_id",
            after="after",
            before="before",
        )
        assert_matches_type(AsyncCursor[BlockedContact], blocked_contact, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncSurge) -> None:

        response = await async_client.blocked_contacts.with_raw_response.list(
            account_id="account_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        blocked_contact = await response.parse()
        assert_matches_type(AsyncCursor[BlockedContact], blocked_contact, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncSurge) -> None:
        async with async_client.blocked_contacts.with_streaming_response.list(
            account_id="account_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            blocked_contact = await response.parse()
            assert_matches_type(AsyncCursor[BlockedContact], blocked_contact, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_list(self, async_client: AsyncSurge) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.blocked_contacts.with_raw_response.list(
                account_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncSurge) -> None:
        blocked_contact = await async_client.blocked_contacts.delete(
            "id",
        )
        assert_matches_type(BlockedContact, blocked_contact, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncSurge) -> None:

        response = await async_client.blocked_contacts.with_raw_response.delete(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        blocked_contact = await response.parse()
        assert_matches_type(BlockedContact, blocked_contact, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncSurge) -> None:
        async with async_client.blocked_contacts.with_streaming_response.delete(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            blocked_contact = await response.parse()
            assert_matches_type(BlockedContact, blocked_contact, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncSurge) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.blocked_contacts.with_raw_response.delete(
                "",
            )
