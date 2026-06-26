---
type: api
method: "GET"
path: "/influencer/me"
state: "active-legacy"
domain: "influencer"
provider_status: "legacy-only"
migration_status: "not-started"
cleanup_status: "not-a-cleanup-candidate"
usage_status: "used"
confidence: "confirmed"
repos:
  - "tagby-app-2.0"
  - "tagby-api-2.0"
providers:
  - "tagby-api-2.0"
used_by:
  - "tagby-app-2.0"
tags:
  - "api"
  - "state/active-legacy"
  - "domain/influencer"
  - "repo/tagby-app-2-0"
  - "repo/tagby-api-2-0"
generated_by: "api_graph_harness"
generated_at: "2026-06-26T02:53:36Z"
---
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
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/influencer|domain: influencer]]
- [[repos/tagby-app-2.0|tagby-app-2.0]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/influencer|domain: influencer]] | Endpoint first path segment |
| `repo` | [[repos/tagby-app-2.0|tagby-app-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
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
  - `tagby-app-2.0/lib/features/launch/login/login_screen.dart#LoginScreen [route-audit: actual]`
  - `tagby-app-2.0/lib/features/launch/sign_up/screen/check_account_screen.dart#CheckAccountScreen [route-audit: actual]`
  - `tagby-app-2.0/lib/features/launch/sign_up/screen/input_social_service_screen.dart#InputSocialServiceScreen [route-audit: actual]`
  - `tagby-app-2.0/lib/features/main_tab/market/screen/nicepay_webview/nicepay_webview_screen.dart#NicePayWebViewScreen [route-audit: actual]`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/applied_campaigns_screen.dart#AppliedCampaignsChildScreen [route-audit: actual]`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/campaign_pre_post_screen.dart#CampaignPrePostScreen [route-audit: actual]`
  - `tagby-app-2.0/lib/features/main_tab/my_page/interest_settings/interest_settings_screen.dart#InterestSettingsScreen [route-audit: actual]`
  - `tagby-app-2.0/lib/features/main_tab/my_page/interest_settings/region_settings_screen.dart#RegionSettingsScreen [route-audit: actual]`
  - `tagby-app-2.0/lib/features/main_tab/my_page/widgets/instagram_biz_id_sheet.dart#InstagramBizIdSheet [route-audit: actual]`
  - `tagby-app-2.0/lib/features/webview/tagby_inapp_webview.dart#TagbyWebViewScreen [route-audit: actual]`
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
- `tagby-app-2.0/lib/features/launch/login/login_screen.dart#LoginScreen [route-audit: actual]`
- `tagby-app-2.0/lib/features/launch/sign_up/screen/check_account_screen.dart#CheckAccountScreen [route-audit: actual]`
- `tagby-app-2.0/lib/features/launch/sign_up/screen/input_social_service_screen.dart#InputSocialServiceScreen [route-audit: actual]`
- `tagby-app-2.0/lib/features/main_tab/market/screen/nicepay_webview/nicepay_webview_screen.dart#NicePayWebViewScreen [route-audit: actual]`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/applied_campaigns_screen.dart#AppliedCampaignsChildScreen [route-audit: actual]`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/campaign_pre_post_screen.dart#CampaignPrePostScreen [route-audit: actual]`
- `tagby-app-2.0/lib/features/main_tab/my_page/interest_settings/interest_settings_screen.dart#InterestSettingsScreen [route-audit: actual]`
- `tagby-app-2.0/lib/features/main_tab/my_page/interest_settings/region_settings_screen.dart#RegionSettingsScreen [route-audit: actual]`
- `tagby-app-2.0/lib/features/main_tab/my_page/widgets/instagram_biz_id_sheet.dart#InstagramBizIdSheet [route-audit: actual]`
- `tagby-app-2.0/lib/features/webview/tagby_inapp_webview.dart#TagbyWebViewScreen [route-audit: actual]`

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

### Migration/alias signal
- Legacy provider exists; no backend counterpart was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->

## Side Effect Watch
<!-- AUTO:SIDE_EFFECT_WATCH_START -->
- [ ] Response field or type changed?
- [ ] App DTO/model parsing affected?
- [ ] Empty/error/loading state affected?
- [ ] Screen-specific behavior affected?
- [ ] Same behavior exists in both `tagby-api-2.0` and `tagby-backend`?
- [ ] Alias or renamed endpoint needs confirmation?
- Provider status: `legacy-only`
- Confidence: `confirmed`
<!-- AUTO:SIDE_EFFECT_WATCH_END -->

## Human Notes
- Purpose: TODO
- Policy: TODO
- Migration decision: TODO
- Delete decision: TODO
- History: created by api_graph_harness at 2026-06-25T08:53:35Z
