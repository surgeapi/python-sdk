# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Union, Iterable
from typing_extensions import Literal, Required, TypeAlias, TypedDict

from .._types import SequenceNotStr

__all__ = [
    "TollFreeCampaignCreateParams",
    "ConsentFlow",
    "ConsentFlowVerbal",
    "ConsentFlowWebForm",
    "ConsentFlowWebFormScreenshot",
    "ConsentFlowText",
    "ConsentFlowPaperForm",
]


class TollFreeCampaignCreateParams(TypedDict, total=False):
    consent_flows: Required[Iterable[ConsentFlow]]

    description: Required[str]
    """An explanation of how the toll-free number will be used."""

    message_samples: Required[SequenceNotStr[str]]

    phone_number_id: Required[str]
    """The toll-free phone number to register."""

    privacy_policy_url: Required[str]

    terms_and_conditions_url: Required[str]

    use_cases: Required[
        List[
            Literal[
                "two_factor_authentication",
                "account_notification",
                "customer_care",
                "charity",
                "delivery_notification",
                "fraud_alert",
                "event",
                "higher_education",
                "k12_education",
                "marketing",
                "polling_voting",
                "political",
                "public_service_announcement",
                "security_alert",
            ]
        ]
    ]

    includes: List[Literal["age_gated"]]


class ConsentFlowVerbal(TypedDict, total=False):
    script: Required[str]

    type: Required[Literal["verbal"]]


class ConsentFlowWebFormScreenshot(TypedDict, total=False):
    reason: Required[Literal["behind_login", "under_construction", "other"]]

    urls: Required[SequenceNotStr[str]]

    reason_other: str


class ConsentFlowWebForm(TypedDict, total=False):
    owner: Required[Literal["brand", "platform"]]

    type: Required[Literal["web_form"]]

    form_url: str

    screenshot: ConsentFlowWebFormScreenshot


class ConsentFlowText(TypedDict, total=False):
    file_urls: Required[SequenceNotStr[str]]

    type: Required[Literal["text"]]

    keywords: SequenceNotStr[str]


class ConsentFlowPaperForm(TypedDict, total=False):
    file_urls: Required[SequenceNotStr[str]]

    type: Required[Literal["paper_form"]]


ConsentFlow: TypeAlias = Union[ConsentFlowVerbal, ConsentFlowWebForm, ConsentFlowText, ConsentFlowPaperForm]
