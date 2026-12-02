# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Union, Optional
from typing_extensions import Literal, TypeAlias

from .._models import BaseModel

__all__ = [
    "TollFreeCampaignConsentFlow",
    "Verbal",
    "WebForm",
    "WebFormScreenshot",
    "WebFormScreenshotScreenshot",
    "Text",
    "PaperForm",
]


class Verbal(BaseModel):
    script: str

    type: Literal["verbal"]


class WebForm(BaseModel):
    form_url: str

    type: Literal["web_form"]


class WebFormScreenshotScreenshot(BaseModel):
    reason: Literal["behind_login", "under_construction", "other"]

    reason_other: Optional[str] = None


class WebFormScreenshot(BaseModel):
    screenshot: WebFormScreenshotScreenshot

    type: Literal["web_form"]


class Text(BaseModel):
    type: Literal["text"]

    keywords: Optional[List[str]] = None


class PaperForm(BaseModel):
    type: Literal["paper_form"]


TollFreeCampaignConsentFlow: TypeAlias = Union[Verbal, WebForm, WebFormScreenshot, Text, PaperForm]
