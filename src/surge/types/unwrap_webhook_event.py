# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Union
from typing_extensions import Annotated, TypeAlias

from .._utils import PropertyInfo
from .call_ended_webhook_event import CallEndedWebhookEvent
from .message_sent_webhook_event import MessageSentWebhookEvent
from .link_followed_webhook_event import LinkFollowedWebhookEvent
from .message_failed_webhook_event import MessageFailedWebhookEvent
from .campaign_warning_webhook_event import CampaignWarningWebhookEvent
from .contact_opted_in_webhook_event import ContactOptedInWebhookEvent
from .message_received_webhook_event import MessageReceivedWebhookEvent
from .campaign_approved_webhook_event import CampaignApprovedWebhookEvent
from .campaign_rejected_webhook_event import CampaignRejectedWebhookEvent
from .contact_opted_out_webhook_event import ContactOptedOutWebhookEvent
from .message_delivered_webhook_event import MessageDeliveredWebhookEvent
from .campaign_submitted_webhook_event import CampaignSubmittedWebhookEvent
from .voicemail_received_webhook_event import VoicemailReceivedWebhookEvent
from .recording_completed_webhook_event import RecordingCompletedWebhookEvent
from .conversation_created_webhook_event import ConversationCreatedWebhookEvent
from .number_import_failed_webhook_event import NumberImportFailedWebhookEvent
from .phone_number_imported_webhook_event import PhoneNumberImportedWebhookEvent
from .call_flow_event_created_webhook_event import CallFlowEventCreatedWebhookEvent
from .caller_id_name_approved_webhook_event import CallerIDNameApprovedWebhookEvent
from .caller_id_name_rejected_webhook_event import CallerIDNameRejectedWebhookEvent
from .caller_id_name_submitted_webhook_event import CallerIDNameSubmittedWebhookEvent
from .phone_number_attached_to_campaign_webhook_event import PhoneNumberAttachedToCampaignWebhookEvent

__all__ = ["UnwrapWebhookEvent"]

UnwrapWebhookEvent: TypeAlias = Annotated[
    Union[
        CallEndedWebhookEvent,
        CallFlowEventCreatedWebhookEvent,
        CallerIDNameApprovedWebhookEvent,
        CallerIDNameRejectedWebhookEvent,
        CallerIDNameSubmittedWebhookEvent,
        CampaignApprovedWebhookEvent,
        CampaignRejectedWebhookEvent,
        CampaignSubmittedWebhookEvent,
        CampaignWarningWebhookEvent,
        ContactOptedInWebhookEvent,
        ContactOptedOutWebhookEvent,
        ConversationCreatedWebhookEvent,
        LinkFollowedWebhookEvent,
        MessageDeliveredWebhookEvent,
        MessageFailedWebhookEvent,
        MessageReceivedWebhookEvent,
        MessageSentWebhookEvent,
        NumberImportFailedWebhookEvent,
        PhoneNumberAttachedToCampaignWebhookEvent,
        PhoneNumberImportedWebhookEvent,
        RecordingCompletedWebhookEvent,
        VoicemailReceivedWebhookEvent,
    ],
    PropertyInfo(discriminator="type"),
]
