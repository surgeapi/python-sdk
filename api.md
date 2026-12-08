# Shared Types

```python
from surge.types import Error
```

# Accounts

Types:

```python
from surge.types import Account, AccountStatus, AccountUsage, Organization
```

Methods:

- <code title="post /accounts">client.accounts.<a href="./src/surge/resources/accounts.py">create</a>(\*\*<a href="src/surge/types/account_create_params.py">params</a>) -> <a href="./src/surge/types/account.py">Account</a></code>
- <code title="get /accounts/{id}">client.accounts.<a href="./src/surge/resources/accounts.py">retrieve</a>(id) -> <a href="./src/surge/types/account.py">Account</a></code>
- <code title="patch /accounts/{id}">client.accounts.<a href="./src/surge/resources/accounts.py">update</a>(id, \*\*<a href="src/surge/types/account_update_params.py">params</a>) -> <a href="./src/surge/types/account.py">Account</a></code>
- <code title="get /accounts">client.accounts.<a href="./src/surge/resources/accounts.py">list</a>(\*\*<a href="src/surge/types/account_list_params.py">params</a>) -> <a href="./src/surge/types/account.py">SyncCursor[Account]</a></code>
- <code title="delete /accounts/{id}">client.accounts.<a href="./src/surge/resources/accounts.py">archive</a>(id) -> <a href="./src/surge/types/account.py">Account</a></code>
- <code title="get /accounts/{account_id}/status">client.accounts.<a href="./src/surge/resources/accounts.py">retrieve_status</a>(account_id, \*\*<a href="src/surge/types/account_retrieve_status_params.py">params</a>) -> <a href="./src/surge/types/account_status.py">AccountStatus</a></code>
- <code title="get /accounts/{account_id}/usage">client.accounts.<a href="./src/surge/resources/accounts.py">retrieve_usage</a>(account_id, \*\*<a href="src/surge/types/account_retrieve_usage_params.py">params</a>) -> <a href="./src/surge/types/account_usage.py">AccountUsage</a></code>

# Attachments

Types:

```python
from surge.types import AttachmentGetFileResponse
```

Methods:

- <code title="get /attachments/{attachment_id}/file">client.attachments.<a href="./src/surge/resources/attachments.py">get_file</a>(attachment_id) -> <a href="./src/surge/types/attachment_get_file_response.py">AttachmentGetFileResponse</a></code>

# Audiences

Types:

```python
from surge.types import AudienceCreateResponse
```

Methods:

- <code title="post /accounts/{account_id}/audiences">client.audiences.<a href="./src/surge/resources/audiences.py">create</a>(account_id, \*\*<a href="src/surge/types/audience_create_params.py">params</a>) -> <a href="./src/surge/types/audience_create_response.py">AudienceCreateResponse</a></code>
- <code title="post /audiences/{audience_id}/contacts">client.audiences.<a href="./src/surge/resources/audiences.py">add_contact</a>(audience_id, \*\*<a href="src/surge/types/audience_add_contact_params.py">params</a>) -> <a href="./src/surge/types/contact.py">Contact</a></code>
- <code title="get /audiences/{audience_id}/contacts">client.audiences.<a href="./src/surge/resources/audiences.py">list_contacts</a>(audience_id, \*\*<a href="src/surge/types/audience_list_contacts_params.py">params</a>) -> <a href="./src/surge/types/contact.py">SyncCursor[Contact]</a></code>

# Blasts

Types:

```python
from surge.types import Blast
```

Methods:

- <code title="post /accounts/{account_id}/blasts">client.blasts.<a href="./src/surge/resources/blasts.py">create</a>(account_id, \*\*<a href="src/surge/types/blast_create_params.py">params</a>) -> <a href="./src/surge/types/blast.py">Blast</a></code>

# BlockedContacts

Types:

```python
from surge.types import BlockedContact
```

Methods:

- <code title="post /accounts/{account_id}/blocked_contacts">client.blocked_contacts.<a href="./src/surge/resources/blocked_contacts.py">create</a>(account_id, \*\*<a href="src/surge/types/blocked_contact_create_params.py">params</a>) -> <a href="./src/surge/types/blocked_contact.py">BlockedContact</a></code>
- <code title="get /accounts/{account_id}/blocked_contacts">client.blocked_contacts.<a href="./src/surge/resources/blocked_contacts.py">list</a>(account_id, \*\*<a href="src/surge/types/blocked_contact_list_params.py">params</a>) -> <a href="./src/surge/types/blocked_contact.py">SyncCursor[BlockedContact]</a></code>
- <code title="delete /blocked_contacts/{id}">client.blocked_contacts.<a href="./src/surge/resources/blocked_contacts.py">delete</a>(id) -> <a href="./src/surge/types/blocked_contact.py">BlockedContact</a></code>

# Campaigns

Types:

```python
from surge.types import Campaign, CampaignResendBrandVerificationMessageResponse
```

Methods:

- <code title="post /accounts/{account_id}/campaigns">client.campaigns.<a href="./src/surge/resources/campaigns.py">create</a>(account_id, \*\*<a href="src/surge/types/campaign_create_params.py">params</a>) -> <a href="./src/surge/types/campaign.py">Campaign</a></code>
- <code title="get /campaigns/{id}">client.campaigns.<a href="./src/surge/resources/campaigns.py">retrieve</a>(id) -> <a href="./src/surge/types/campaign.py">Campaign</a></code>
- <code title="patch /campaigns/{id}">client.campaigns.<a href="./src/surge/resources/campaigns.py">update</a>(id, \*\*<a href="src/surge/types/campaign_update_params.py">params</a>) -> <a href="./src/surge/types/campaign.py">Campaign</a></code>
- <code title="get /accounts/{account_id}/campaigns">client.campaigns.<a href="./src/surge/resources/campaigns.py">list</a>(account_id, \*\*<a href="src/surge/types/campaign_list_params.py">params</a>) -> <a href="./src/surge/types/campaign.py">SyncCursor[Campaign]</a></code>
- <code title="post /accounts/{account_id}/brand_verification_messages">client.campaigns.<a href="./src/surge/resources/campaigns.py">resend_brand_verification_message</a>(account_id) -> <a href="./src/surge/types/campaign_resend_brand_verification_message_response.py">CampaignResendBrandVerificationMessageResponse</a></code>

# Contacts

Types:

```python
from surge.types import Contact
```

Methods:

- <code title="post /accounts/{account_id}/contacts">client.contacts.<a href="./src/surge/resources/contacts.py">create</a>(account_id, \*\*<a href="src/surge/types/contact_create_params.py">params</a>) -> <a href="./src/surge/types/contact.py">Contact</a></code>
- <code title="get /contacts/{id}">client.contacts.<a href="./src/surge/resources/contacts.py">retrieve</a>(id) -> <a href="./src/surge/types/contact.py">Contact</a></code>
- <code title="patch /contacts/{id}">client.contacts.<a href="./src/surge/resources/contacts.py">update</a>(id, \*\*<a href="src/surge/types/contact_update_params.py">params</a>) -> <a href="./src/surge/types/contact.py">Contact</a></code>
- <code title="get /accounts/{account_id}/contacts">client.contacts.<a href="./src/surge/resources/contacts.py">list</a>(account_id, \*\*<a href="src/surge/types/contact_list_params.py">params</a>) -> <a href="./src/surge/types/contact.py">SyncCursor[Contact]</a></code>

# Messages

Types:

```python
from surge.types import Message
```

Methods:

- <code title="post /accounts/{account_id}/messages">client.messages.<a href="./src/surge/resources/messages.py">create</a>(account_id, \*\*<a href="src/surge/types/message_create_params.py">params</a>) -> <a href="./src/surge/types/message.py">Message</a></code>
- <code title="get /messages/{id}">client.messages.<a href="./src/surge/resources/messages.py">retrieve</a>(id) -> <a href="./src/surge/types/message.py">Message</a></code>
- <code title="get /accounts/{account_id}/messages">client.messages.<a href="./src/surge/resources/messages.py">list</a>(account_id, \*\*<a href="src/surge/types/message_list_params.py">params</a>) -> <a href="./src/surge/types/message.py">SyncCursor[Message]</a></code>

# PhoneNumbers

Types:

```python
from surge.types import PhoneNumber, PhoneNumberListAvailableNumbersResponse
```

Methods:

- <code title="get /phone_numbers/{id}">client.phone_numbers.<a href="./src/surge/resources/phone_numbers.py">retrieve</a>(id) -> <a href="./src/surge/types/phone_number.py">PhoneNumber</a></code>
- <code title="patch /phone_numbers/{id}">client.phone_numbers.<a href="./src/surge/resources/phone_numbers.py">update</a>(id, \*\*<a href="src/surge/types/phone_number_update_params.py">params</a>) -> <a href="./src/surge/types/phone_number.py">PhoneNumber</a></code>
- <code title="get /accounts/{account_id}/phone_numbers">client.phone_numbers.<a href="./src/surge/resources/phone_numbers.py">list</a>(account_id, \*\*<a href="src/surge/types/phone_number_list_params.py">params</a>) -> <a href="./src/surge/types/phone_number.py">SyncCursor[PhoneNumber]</a></code>
- <code title="get /accounts/{account_id}/available_phone_numbers">client.phone_numbers.<a href="./src/surge/resources/phone_numbers.py">list_available_numbers</a>(account_id, \*\*<a href="src/surge/types/phone_number_list_available_numbers_params.py">params</a>) -> <a href="./src/surge/types/phone_number_list_available_numbers_response.py">SyncCursor[PhoneNumberListAvailableNumbersResponse]</a></code>
- <code title="post /accounts/{account_id}/phone_numbers">client.phone_numbers.<a href="./src/surge/resources/phone_numbers.py">purchase</a>(account_id, \*\*<a href="src/surge/types/phone_number_purchase_params.py">params</a>) -> <a href="./src/surge/types/phone_number.py">PhoneNumber</a></code>
- <code title="delete /phone_numbers/{id}">client.phone_numbers.<a href="./src/surge/resources/phone_numbers.py">release</a>(id) -> <a href="./src/surge/types/phone_number.py">PhoneNumber</a></code>

# Recordings

Types:

```python
from surge.types import (
    RecordingRetrieveResponse,
    RecordingListResponse,
    RecordingDeleteResponse,
    RecordingGetFileResponse,
)
```

Methods:

- <code title="get /recordings/{id}">client.recordings.<a href="./src/surge/resources/recordings.py">retrieve</a>(id) -> <a href="./src/surge/types/recording_retrieve_response.py">RecordingRetrieveResponse</a></code>
- <code title="get /accounts/{account_id}/recordings">client.recordings.<a href="./src/surge/resources/recordings.py">list</a>(account_id, \*\*<a href="src/surge/types/recording_list_params.py">params</a>) -> <a href="./src/surge/types/recording_list_response.py">SyncCursor[RecordingListResponse]</a></code>
- <code title="delete /recordings/{id}">client.recordings.<a href="./src/surge/resources/recordings.py">delete</a>(id) -> <a href="./src/surge/types/recording_delete_response.py">RecordingDeleteResponse</a></code>
- <code title="get /recordings/{recording_id}/file">client.recordings.<a href="./src/surge/resources/recordings.py">get_file</a>(recording_id) -> <a href="./src/surge/types/recording_get_file_response.py">RecordingGetFileResponse</a></code>

# TollFreeCampaigns

Types:

```python
from surge.types import TollFreeCampaign, TollFreeCampaignConsentFlow
```

Methods:

- <code title="post /accounts/{account_id}/toll_free_campaigns">client.toll_free_campaigns.<a href="./src/surge/resources/toll_free_campaigns.py">create</a>(account_id, \*\*<a href="src/surge/types/toll_free_campaign_create_params.py">params</a>) -> <a href="./src/surge/types/toll_free_campaign.py">TollFreeCampaign</a></code>
- <code title="get /toll_free_campaigns/{campaign_id}">client.toll_free_campaigns.<a href="./src/surge/resources/toll_free_campaigns.py">retrieve</a>(campaign_id) -> <a href="./src/surge/types/toll_free_campaign.py">TollFreeCampaign</a></code>
- <code title="patch /toll_free_campaigns/{campaign_id}">client.toll_free_campaigns.<a href="./src/surge/resources/toll_free_campaigns.py">update</a>(campaign_id, \*\*<a href="src/surge/types/toll_free_campaign_update_params.py">params</a>) -> <a href="./src/surge/types/toll_free_campaign.py">TollFreeCampaign</a></code>
- <code title="get /accounts/{account_id}/toll_free_campaigns">client.toll_free_campaigns.<a href="./src/surge/resources/toll_free_campaigns.py">list</a>(account_id, \*\*<a href="src/surge/types/toll_free_campaign_list_params.py">params</a>) -> <a href="./src/surge/types/toll_free_campaign.py">SyncCursor[TollFreeCampaign]</a></code>

# Users

Types:

```python
from surge.types import User, UserTokenResponse
```

Methods:

- <code title="post /accounts/{account_id}/users">client.users.<a href="./src/surge/resources/users.py">create</a>(account_id, \*\*<a href="src/surge/types/user_create_params.py">params</a>) -> <a href="./src/surge/types/user.py">User</a></code>
- <code title="get /users/{id}">client.users.<a href="./src/surge/resources/users.py">retrieve</a>(id) -> <a href="./src/surge/types/user.py">User</a></code>
- <code title="patch /users/{id}">client.users.<a href="./src/surge/resources/users.py">update</a>(id, \*\*<a href="src/surge/types/user_update_params.py">params</a>) -> <a href="./src/surge/types/user.py">User</a></code>
- <code title="get /accounts/{account_id}/users">client.users.<a href="./src/surge/resources/users.py">list</a>(account_id, \*\*<a href="src/surge/types/user_list_params.py">params</a>) -> <a href="./src/surge/types/user.py">SyncCursor[User]</a></code>
- <code title="delete /users/{id}">client.users.<a href="./src/surge/resources/users.py">delete</a>(id) -> <a href="./src/surge/types/user.py">User</a></code>
- <code title="post /users/{user_id}/tokens">client.users.<a href="./src/surge/resources/users.py">create_token</a>(user_id, \*\*<a href="src/surge/types/user_create_token_params.py">params</a>) -> <a href="./src/surge/types/user_token_response.py">UserTokenResponse</a></code>

# Verifications

Types:

```python
from surge.types import Verification, VerificationCheck
```

Methods:

- <code title="post /accounts/{account_id}/verifications">client.verifications.<a href="./src/surge/resources/verifications.py">create</a>(account_id, \*\*<a href="src/surge/types/verification_create_params.py">params</a>) -> <a href="./src/surge/types/verification.py">Verification</a></code>
- <code title="post /verifications/{id}/checks">client.verifications.<a href="./src/surge/resources/verifications.py">check</a>(id, \*\*<a href="src/surge/types/verification_check_params.py">params</a>) -> <a href="./src/surge/types/verification_check.py">VerificationCheck</a></code>

# Webhooks

Types:

```python
from surge.types import (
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
    UnwrapWebhookEvent,
)
```
