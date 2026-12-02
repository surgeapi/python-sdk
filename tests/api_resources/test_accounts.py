# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from surge import Surge, AsyncSurge
from surge.types import (
    Account,
    AccountUsage,
    AccountStatus,
)
from tests.utils import assert_matches_type
from surge._utils import parse_datetime
from surge.pagination import SyncCursor, AsyncCursor

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestAccounts:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Surge) -> None:
        account = client.accounts.create(
            name="Account #2840 - DT Precision Auto",
        )
        assert_matches_type(Account, account, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Surge) -> None:
        account = client.accounts.create(
            name="Account #2840 - DT Precision Auto",
            brand_name="DT Precision Auto",
            organization={
                "address": {
                    "country": "US",
                    "line1": "2640 Huron St",
                    "line2": None,
                    "locality": "Los Angeles",
                    "name": "DT Precision Auto",
                    "postal_code": "90065",
                    "region": "CA",
                },
                "contact": {
                    "email": "dom@dtprecisionauto.com",
                    "first_name": "Dominic",
                    "last_name": "Toretto",
                    "phone_number": "+13235556439",
                    "title": "other",
                    "title_other": "Owner",
                },
                "country": "US",
                "email": "dom@dtprecisionauto.com",
                "identifier": "123456789",
                "identifier_type": "ein",
                "industry": "automotive",
                "mobile_number": "+13235556439",
                "regions_of_operation": ["usa_and_canada"],
                "registered_name": "DT Precision Auto LLC",
                "stock_exchange": None,
                "stock_symbol": None,
                "type": "llc",
                "website": "https://dtprecisionauto.com",
            },
            time_zone="America/Los_Angeles",
        )
        assert_matches_type(Account, account, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Surge) -> None:

        response = client.accounts.with_raw_response.create(
            name="Account #2840 - DT Precision Auto",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        account = response.parse()
        assert_matches_type(Account, account, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Surge) -> None:
        with client.accounts.with_streaming_response.create(
            name="Account #2840 - DT Precision Auto",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            account = response.parse()
            assert_matches_type(Account, account, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Surge) -> None:
        account = client.accounts.retrieve(
            "acct_01jpqjvfg9enpt7pyxd60pcmxj",
        )
        assert_matches_type(Account, account, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Surge) -> None:

        response = client.accounts.with_raw_response.retrieve(
            "acct_01jpqjvfg9enpt7pyxd60pcmxj",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        account = response.parse()
        assert_matches_type(Account, account, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Surge) -> None:
        with client.accounts.with_streaming_response.retrieve(
            "acct_01jpqjvfg9enpt7pyxd60pcmxj",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            account = response.parse()
            assert_matches_type(Account, account, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: Surge) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.accounts.with_raw_response.retrieve(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update(self, client: Surge) -> None:
        account = client.accounts.update(
            id="acct_01jpqjvfg9enpt7pyxd60pcmxj",
        )
        assert_matches_type(Account, account, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params(self, client: Surge) -> None:
        account = client.accounts.update(
            id="acct_01jpqjvfg9enpt7pyxd60pcmxj",
            brand_name="DT Precision Auto",
            name="D·T Precision Auto Shop",
            organization={
                "address": {
                    "country": "US",
                    "line1": "2640 Huron St",
                    "line2": None,
                    "locality": "Los Angeles",
                    "name": "DT Precision Auto",
                    "postal_code": "90065",
                    "region": "CA",
                },
                "contact": {
                    "email": "dom@dtprecisionauto.com",
                    "first_name": "Dominic",
                    "last_name": "Toretto",
                    "phone_number": "+13235556439",
                    "title": "other",
                    "title_other": "Owner",
                },
                "country": "US",
                "email": "dom@dtprecisionauto.com",
                "identifier": "123456789",
                "identifier_type": "ein",
                "industry": "automotive",
                "mobile_number": "+13235556439",
                "regions_of_operation": ["usa_and_canada"],
                "registered_name": "DT Precision Auto LLC",
                "stock_exchange": None,
                "stock_symbol": None,
                "type": "llc",
                "website": "https://dtprecisionauto.com",
            },
            time_zone="America/Los_Angeles",
        )
        assert_matches_type(Account, account, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update(self, client: Surge) -> None:

        response = client.accounts.with_raw_response.update(
            id="acct_01jpqjvfg9enpt7pyxd60pcmxj",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        account = response.parse()
        assert_matches_type(Account, account, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update(self, client: Surge) -> None:
        with client.accounts.with_streaming_response.update(
            id="acct_01jpqjvfg9enpt7pyxd60pcmxj",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            account = response.parse()
            assert_matches_type(Account, account, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update(self, client: Surge) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.accounts.with_raw_response.update(
                id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Surge) -> None:
        account = client.accounts.list()
        assert_matches_type(SyncCursor[Account], account, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Surge) -> None:
        account = client.accounts.list(
            after="after",
            before="before",
        )
        assert_matches_type(SyncCursor[Account], account, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Surge) -> None:

        response = client.accounts.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        account = response.parse()
        assert_matches_type(SyncCursor[Account], account, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Surge) -> None:
        with client.accounts.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            account = response.parse()
            assert_matches_type(SyncCursor[Account], account, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_archive(self, client: Surge) -> None:
        account = client.accounts.archive(
            "acct_01jpqjvfg9enpt7pyxd60pcmxj",
        )
        assert_matches_type(Account, account, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_archive(self, client: Surge) -> None:

        response = client.accounts.with_raw_response.archive(
            "acct_01jpqjvfg9enpt7pyxd60pcmxj",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        account = response.parse()
        assert_matches_type(Account, account, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_archive(self, client: Surge) -> None:
        with client.accounts.with_streaming_response.archive(
            "acct_01jpqjvfg9enpt7pyxd60pcmxj",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            account = response.parse()
            assert_matches_type(Account, account, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_archive(self, client: Surge) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.accounts.with_raw_response.archive(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_status(self, client: Surge) -> None:
        account = client.accounts.retrieve_status(
            account_id="acct_01jpqjvfg9enpt7pyxd60pcmxj",
        )
        assert_matches_type(AccountStatus, account, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_status_with_all_params(self, client: Surge) -> None:
        account = client.accounts.retrieve_status(
            account_id="acct_01jpqjvfg9enpt7pyxd60pcmxj",
            capabilities=["local_messaging"],
        )
        assert_matches_type(AccountStatus, account, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve_status(self, client: Surge) -> None:

        response = client.accounts.with_raw_response.retrieve_status(
            account_id="acct_01jpqjvfg9enpt7pyxd60pcmxj",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        account = response.parse()
        assert_matches_type(AccountStatus, account, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve_status(self, client: Surge) -> None:
        with client.accounts.with_streaming_response.retrieve_status(
            account_id="acct_01jpqjvfg9enpt7pyxd60pcmxj",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            account = response.parse()
            assert_matches_type(AccountStatus, account, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve_status(self, client: Surge) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.accounts.with_raw_response.retrieve_status(
                account_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_usage(self, client: Surge) -> None:
        account = client.accounts.retrieve_usage(
            account_id="acct_01j9a43avnfqzbjfch6pygv1td",
            end_time=parse_datetime("2026-04-09T16:03:00Z"),
            start_time=parse_datetime("2026-04-09T15:03:00Z"),
        )
        assert_matches_type(AccountUsage, account, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve_usage(self, client: Surge) -> None:

        response = client.accounts.with_raw_response.retrieve_usage(
            account_id="acct_01j9a43avnfqzbjfch6pygv1td",
            end_time=parse_datetime("2026-04-09T16:03:00Z"),
            start_time=parse_datetime("2026-04-09T15:03:00Z"),
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        account = response.parse()
        assert_matches_type(AccountUsage, account, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve_usage(self, client: Surge) -> None:
        with client.accounts.with_streaming_response.retrieve_usage(
            account_id="acct_01j9a43avnfqzbjfch6pygv1td",
            end_time=parse_datetime("2026-04-09T16:03:00Z"),
            start_time=parse_datetime("2026-04-09T15:03:00Z"),
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            account = response.parse()
            assert_matches_type(AccountUsage, account, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve_usage(self, client: Surge) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            client.accounts.with_raw_response.retrieve_usage(
                account_id="",
                end_time=parse_datetime("2026-04-09T16:03:00Z"),
                start_time=parse_datetime("2026-04-09T15:03:00Z"),
            )


class TestAsyncAccounts:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncSurge) -> None:
        account = await async_client.accounts.create(
            name="Account #2840 - DT Precision Auto",
        )
        assert_matches_type(Account, account, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncSurge) -> None:
        account = await async_client.accounts.create(
            name="Account #2840 - DT Precision Auto",
            brand_name="DT Precision Auto",
            organization={
                "address": {
                    "country": "US",
                    "line1": "2640 Huron St",
                    "line2": None,
                    "locality": "Los Angeles",
                    "name": "DT Precision Auto",
                    "postal_code": "90065",
                    "region": "CA",
                },
                "contact": {
                    "email": "dom@dtprecisionauto.com",
                    "first_name": "Dominic",
                    "last_name": "Toretto",
                    "phone_number": "+13235556439",
                    "title": "other",
                    "title_other": "Owner",
                },
                "country": "US",
                "email": "dom@dtprecisionauto.com",
                "identifier": "123456789",
                "identifier_type": "ein",
                "industry": "automotive",
                "mobile_number": "+13235556439",
                "regions_of_operation": ["usa_and_canada"],
                "registered_name": "DT Precision Auto LLC",
                "stock_exchange": None,
                "stock_symbol": None,
                "type": "llc",
                "website": "https://dtprecisionauto.com",
            },
            time_zone="America/Los_Angeles",
        )
        assert_matches_type(Account, account, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncSurge) -> None:

        response = await async_client.accounts.with_raw_response.create(
            name="Account #2840 - DT Precision Auto",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        account = await response.parse()
        assert_matches_type(Account, account, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncSurge) -> None:
        async with async_client.accounts.with_streaming_response.create(
            name="Account #2840 - DT Precision Auto",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            account = await response.parse()
            assert_matches_type(Account, account, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncSurge) -> None:
        account = await async_client.accounts.retrieve(
            "acct_01jpqjvfg9enpt7pyxd60pcmxj",
        )
        assert_matches_type(Account, account, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncSurge) -> None:

        response = await async_client.accounts.with_raw_response.retrieve(
            "acct_01jpqjvfg9enpt7pyxd60pcmxj",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        account = await response.parse()
        assert_matches_type(Account, account, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncSurge) -> None:
        async with async_client.accounts.with_streaming_response.retrieve(
            "acct_01jpqjvfg9enpt7pyxd60pcmxj",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            account = await response.parse()
            assert_matches_type(Account, account, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncSurge) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.accounts.with_raw_response.retrieve(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update(self, async_client: AsyncSurge) -> None:
        account = await async_client.accounts.update(
            id="acct_01jpqjvfg9enpt7pyxd60pcmxj",
        )
        assert_matches_type(Account, account, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncSurge) -> None:
        account = await async_client.accounts.update(
            id="acct_01jpqjvfg9enpt7pyxd60pcmxj",
            brand_name="DT Precision Auto",
            name="D·T Precision Auto Shop",
            organization={
                "address": {
                    "country": "US",
                    "line1": "2640 Huron St",
                    "line2": None,
                    "locality": "Los Angeles",
                    "name": "DT Precision Auto",
                    "postal_code": "90065",
                    "region": "CA",
                },
                "contact": {
                    "email": "dom@dtprecisionauto.com",
                    "first_name": "Dominic",
                    "last_name": "Toretto",
                    "phone_number": "+13235556439",
                    "title": "other",
                    "title_other": "Owner",
                },
                "country": "US",
                "email": "dom@dtprecisionauto.com",
                "identifier": "123456789",
                "identifier_type": "ein",
                "industry": "automotive",
                "mobile_number": "+13235556439",
                "regions_of_operation": ["usa_and_canada"],
                "registered_name": "DT Precision Auto LLC",
                "stock_exchange": None,
                "stock_symbol": None,
                "type": "llc",
                "website": "https://dtprecisionauto.com",
            },
            time_zone="America/Los_Angeles",
        )
        assert_matches_type(Account, account, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update(self, async_client: AsyncSurge) -> None:

        response = await async_client.accounts.with_raw_response.update(
            id="acct_01jpqjvfg9enpt7pyxd60pcmxj",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        account = await response.parse()
        assert_matches_type(Account, account, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncSurge) -> None:
        async with async_client.accounts.with_streaming_response.update(
            id="acct_01jpqjvfg9enpt7pyxd60pcmxj",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            account = await response.parse()
            assert_matches_type(Account, account, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update(self, async_client: AsyncSurge) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.accounts.with_raw_response.update(
                id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncSurge) -> None:
        account = await async_client.accounts.list()
        assert_matches_type(AsyncCursor[Account], account, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncSurge) -> None:
        account = await async_client.accounts.list(
            after="after",
            before="before",
        )
        assert_matches_type(AsyncCursor[Account], account, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncSurge) -> None:

        response = await async_client.accounts.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        account = await response.parse()
        assert_matches_type(AsyncCursor[Account], account, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncSurge) -> None:
        async with async_client.accounts.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            account = await response.parse()
            assert_matches_type(AsyncCursor[Account], account, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_archive(self, async_client: AsyncSurge) -> None:
        account = await async_client.accounts.archive(
            "acct_01jpqjvfg9enpt7pyxd60pcmxj",
        )
        assert_matches_type(Account, account, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_archive(self, async_client: AsyncSurge) -> None:

        response = await async_client.accounts.with_raw_response.archive(
            "acct_01jpqjvfg9enpt7pyxd60pcmxj",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        account = await response.parse()
        assert_matches_type(Account, account, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_archive(self, async_client: AsyncSurge) -> None:
        async with async_client.accounts.with_streaming_response.archive(
            "acct_01jpqjvfg9enpt7pyxd60pcmxj",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            account = await response.parse()
            assert_matches_type(Account, account, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_archive(self, async_client: AsyncSurge) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.accounts.with_raw_response.archive(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_status(self, async_client: AsyncSurge) -> None:
        account = await async_client.accounts.retrieve_status(
            account_id="acct_01jpqjvfg9enpt7pyxd60pcmxj",
        )
        assert_matches_type(AccountStatus, account, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_status_with_all_params(self, async_client: AsyncSurge) -> None:
        account = await async_client.accounts.retrieve_status(
            account_id="acct_01jpqjvfg9enpt7pyxd60pcmxj",
            capabilities=["local_messaging"],
        )
        assert_matches_type(AccountStatus, account, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve_status(self, async_client: AsyncSurge) -> None:

        response = await async_client.accounts.with_raw_response.retrieve_status(
            account_id="acct_01jpqjvfg9enpt7pyxd60pcmxj",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        account = await response.parse()
        assert_matches_type(AccountStatus, account, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve_status(self, async_client: AsyncSurge) -> None:
        async with async_client.accounts.with_streaming_response.retrieve_status(
            account_id="acct_01jpqjvfg9enpt7pyxd60pcmxj",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            account = await response.parse()
            assert_matches_type(AccountStatus, account, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve_status(self, async_client: AsyncSurge) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.accounts.with_raw_response.retrieve_status(
                account_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_usage(self, async_client: AsyncSurge) -> None:
        account = await async_client.accounts.retrieve_usage(
            account_id="acct_01j9a43avnfqzbjfch6pygv1td",
            end_time=parse_datetime("2026-04-09T16:03:00Z"),
            start_time=parse_datetime("2026-04-09T15:03:00Z"),
        )
        assert_matches_type(AccountUsage, account, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve_usage(self, async_client: AsyncSurge) -> None:

        response = await async_client.accounts.with_raw_response.retrieve_usage(
            account_id="acct_01j9a43avnfqzbjfch6pygv1td",
            end_time=parse_datetime("2026-04-09T16:03:00Z"),
            start_time=parse_datetime("2026-04-09T15:03:00Z"),
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        account = await response.parse()
        assert_matches_type(AccountUsage, account, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve_usage(self, async_client: AsyncSurge) -> None:
        async with async_client.accounts.with_streaming_response.retrieve_usage(
            account_id="acct_01j9a43avnfqzbjfch6pygv1td",
            end_time=parse_datetime("2026-04-09T16:03:00Z"),
            start_time=parse_datetime("2026-04-09T15:03:00Z"),
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            account = await response.parse()
            assert_matches_type(AccountUsage, account, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve_usage(self, async_client: AsyncSurge) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `account_id` but received ''"):
            await async_client.accounts.with_raw_response.retrieve_usage(
                account_id="",
                end_time=parse_datetime("2026-04-09T16:03:00Z"),
                start_time=parse_datetime("2026-04-09T15:03:00Z"),
            )
