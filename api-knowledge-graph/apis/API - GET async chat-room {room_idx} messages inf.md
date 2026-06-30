# [API] GET /async/chat-room/{room_idx}/messages/inf/

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Async Chat Room {Room Idx} Messages Inf |
| Method | `GET` |
| Path | `/async/chat-room/{room_idx}/messages/inf/` |
| Current state | `active-provider` |
| Used by | `tagby-app-2.0` |
| Provided by | `tagby-async-2.0, tagby-backend` |
| Provider status | `multi-provider` |
| Migration status | `mapped` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `mixed_needs_removal_review` |
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/async|domain: async]]
- [[repos/tagby-app-2.0|tagby-app-2.0]]
- [[repos/tagby-async-2.0|tagby-async-2.0]]
- [[repos/tagby-backend|tagby-backend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/async|domain: async]] | Endpoint first path segment |
| `repo` | [[repos/tagby-app-2.0|tagby-app-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-async-2.0|tagby-async-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-app-2.0
- API client: `GET ChatApi.getChatMessagesLegacy`
- API client file: `tagby-app-2.0/lib/data/network/api/chat_api.dart`
- Repository method(s): `request`
- Repository caller(s):
  - `tagby-app-2.0/lib/data/repository/remote/impl/chatting_repository.dart#request`
- Business logic caller(s):
  - `tagby-app-2.0/lib/features/campaign/applicate/widgets/submit_button.dart`
  - `tagby-app-2.0/lib/features/campaign/screen/delivery_track_html_render_screen.dart`
  - `tagby-app-2.0/lib/features/chatting/chatting_bloc.dart`
  - `tagby-app-2.0/lib/features/file_box/file_box_webview_screen.dart`
  - `tagby-app-2.0/lib/features/instagram_oauth/instagram_oauth_screen.dart`
  - `tagby-app-2.0/lib/features/launch/login/login_screen.dart`
  - `tagby-app-2.0/lib/features/launch/sign_up/screen/check_account_screen.dart`
  - `tagby-app-2.0/lib/features/launch/sign_up/screen/input_social_service_screen.dart`
  - `tagby-app-2.0/lib/features/main_tab/browse_page/widgets/exp_open_popup.dart`
  - `tagby-app-2.0/lib/features/main_tab/main_tab_bloc.dart`
  - `tagby-app-2.0/lib/features/main_tab/market/screen/nicepay_webview/nicepay_webview_bloc.dart`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/applied_campaigns_screen.dart`
- Screen/UI candidate(s):
  - `tagby-app-2.0/lib/features/launch/login/login_screen.dart#LoginScreen [route-audit: app_live_entrypoint]`
  - `tagby-app-2.0/lib/features/launch/sign_up/screen/check_account_screen.dart#CheckAccountScreen [route-audit: app_live_entrypoint]`
  - `tagby-app-2.0/lib/features/launch/sign_up/screen/input_social_service_screen.dart#InputSocialServiceScreen [route-audit: app_live_entrypoint]`
  - `tagby-app-2.0/lib/features/main_tab/main_tab_screen.dart#MainTabScreen [route-audit: app_live_entrypoint]`
  - `tagby-app-2.0/lib/features/main_tab/market/screen/nicepay_webview/nicepay_webview_screen.dart#NicePayWebViewScreen [route-audit: app_live_entrypoint]`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/applied_campaigns_screen.dart#AppliedCampaignsChildScreen [route-audit: app_live_entrypoint]`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/applied_campaigns_screen.dart#AppliedCampaignsScreen [route-audit: app_dead_screen_candidate]`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/campaign_pre_post_screen.dart#CampaignPrePostScreen [route-audit: app_live_entrypoint]`
  - `tagby-app-2.0/lib/features/main_tab/my_page/interest_settings/interest_settings_screen.dart#InterestSettingsScreen [route-audit: app_live_entrypoint]`
  - `tagby-app-2.0/lib/features/main_tab/my_page/interest_settings/region_settings_screen.dart#RegionSettingsScreen [route-audit: app_live_entrypoint]`
  - `tagby-app-2.0/lib/features/main_tab/my_page/legacy_my_page_screen.dart#LegacyMyPageScreen [route-audit: app_dead_screen_candidate]`
  - `tagby-app-2.0/lib/features/main_tab/my_page/widgets/instagram_biz_id_sheet.dart#InstagramBizIdSheet [route-audit: app_live_entrypoint]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `GET /chat-room/message/list/inf`
  - Handler: `get_chat_message_list_for_inf`
  - Source: `tagby-backend/application/api/src/endpoint/chat/chat.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered

### tagby-async-2.0
- Route: `GET /chat-room/message/list/inf`
  - Handler: `get_chat_message_list_for_inf`
  - Source: `tagby-async-2.0/src/endpoint/chat/chat.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-provider`
- Cleanup candidate: `none`

### App screen impact
- `tagby-app-2.0/lib/features/launch/login/login_screen.dart#LoginScreen [route-audit: app_live_entrypoint]`
- `tagby-app-2.0/lib/features/launch/sign_up/screen/check_account_screen.dart#CheckAccountScreen [route-audit: app_live_entrypoint]`
- `tagby-app-2.0/lib/features/launch/sign_up/screen/input_social_service_screen.dart#InputSocialServiceScreen [route-audit: app_live_entrypoint]`
- `tagby-app-2.0/lib/features/main_tab/main_tab_screen.dart#MainTabScreen [route-audit: app_live_entrypoint]`
- `tagby-app-2.0/lib/features/main_tab/market/screen/nicepay_webview/nicepay_webview_screen.dart#NicePayWebViewScreen [route-audit: app_live_entrypoint]`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/applied_campaigns_screen.dart#AppliedCampaignsChildScreen [route-audit: app_live_entrypoint]`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/applied_campaigns_screen.dart#AppliedCampaignsScreen [route-audit: app_dead_screen_candidate]`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/campaign_pre_post_screen.dart#CampaignPrePostScreen [route-audit: app_live_entrypoint]`
- `tagby-app-2.0/lib/features/main_tab/my_page/interest_settings/interest_settings_screen.dart#InterestSettingsScreen [route-audit: app_live_entrypoint]`
- `tagby-app-2.0/lib/features/main_tab/my_page/interest_settings/region_settings_screen.dart#RegionSettingsScreen [route-audit: app_live_entrypoint]`
- `tagby-app-2.0/lib/features/main_tab/my_page/legacy_my_page_screen.dart#LegacyMyPageScreen [route-audit: app_dead_screen_candidate]`
- `tagby-app-2.0/lib/features/main_tab/my_page/widgets/instagram_biz_id_sheet.dart#InstagramBizIdSheet [route-audit: app_live_entrypoint]`

### App logic impact
- `tagby-app-2.0/lib/data/repository/remote/impl/chatting_repository.dart#request`
- `tagby-app-2.0/lib/features/campaign/applicate/widgets/submit_button.dart`
- `tagby-app-2.0/lib/features/campaign/screen/delivery_track_html_render_screen.dart`
- `tagby-app-2.0/lib/features/chatting/chatting_bloc.dart`
- `tagby-app-2.0/lib/features/file_box/file_box_webview_screen.dart`
- `tagby-app-2.0/lib/features/instagram_oauth/instagram_oauth_screen.dart`
- `tagby-app-2.0/lib/features/launch/login/login_screen.dart`
- `tagby-app-2.0/lib/features/launch/sign_up/screen/check_account_screen.dart`
- `tagby-app-2.0/lib/features/launch/sign_up/screen/input_social_service_screen.dart`
- `tagby-app-2.0/lib/features/main_tab/browse_page/widgets/exp_open_popup.dart`
- `tagby-app-2.0/lib/features/main_tab/main_tab_bloc.dart`
- `tagby-app-2.0/lib/features/main_tab/market/screen/nicepay_webview/nicepay_webview_bloc.dart`

### Backend impact
- `tagby-backend/application/api/src/endpoint/chat/chat.py`

### Legacy impact
- not discovered

### Other provider impact
- `tagby-async-2.0/src/endpoint/chat/chat.py`

### Migration/alias signal
- Backend provider exists; no exact legacy provider was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `provider-alias` | [[apis/API - GET chat-room message list inf|GET /chat-room/message/list/inf]] | App endpoint maps to a different provider/API path |
<!-- AUTO:RELATED_APIS_END -->
