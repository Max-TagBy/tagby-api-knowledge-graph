# [API] GET /influencer/me

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Influencer Me |
| Method | `GET` |
| Path | `/influencer/me` |
| Current state | `active-legacy` |
| Used by | `tagby-app-2.0` |
| Provided by | `tagby-api-2.0` |
| Provider status | `legacy-only` |
| Migration status | `not-started` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `mixed_needs_removal_review` |
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/influencer|domain: influencer]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]
- [[repos/tagby-app-2.0|tagby-app-2.0]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/influencer|domain: influencer]] | Endpoint first path segment |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-app-2.0|tagby-app-2.0]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-app-2.0
- API client: `GET InfluencerApi.getMe`
- API client file: `tagby-app-2.0/lib/data/network/api/influencer_api.dart`
- Repository method(s): `request`
- Repository caller(s):
  - `tagby-app-2.0/lib/data/repository/remote/impl/influencer_repository.dart#request`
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
- not discovered

### tagby-api-2.0
- Route: `GET /influencer/me`
  - Handler: `InfluencerInfoViewSet.me`
  - Source: `tagby-api-2.0/tagby_api/views/influencer.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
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
- `tagby-app-2.0/lib/data/repository/remote/impl/influencer_repository.dart#request`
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
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/influencer.py`

### Other provider impact
- not discovered

### Migration/alias signal
- Legacy provider exists; no backend counterpart was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
