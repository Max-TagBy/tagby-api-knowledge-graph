---
type: api
method: "GET"
path: "/campaign/{pk}/inf"
state: "active-legacy"
domain: "campaign"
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
  - "domain/campaign"
  - "repo/tagby-app-2-0"
  - "repo/tagby-api-2-0"
generated_by: "api_graph_harness"
generated_at: "2026-06-26T02:53:36Z"
---
# [API] GET /campaign/{pk}/inf

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Campaign {Pk} Inf |
| Method | `GET` |
| Path | `/campaign/{pk}/inf` |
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
- [[domains/campaign|domain: campaign]]
- [[repos/tagby-app-2.0|tagby-app-2.0]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/campaign|domain: campaign]] | Endpoint first path segment |
| `repo` | [[repos/tagby-app-2.0|tagby-app-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-app-2.0
- API client: `GET CampaignApi.getCampaignDetail`
- API client file: `tagby-app-2.0/lib/data/network/api/campaign_api.dart`
- Repository method(s): `getCampaignDetail`
- Repository caller(s):
  - `tagby-app-2.0/lib/data/repository/remote/impl/campaign_repository.dart#getCampaignDetail`
- Business logic caller(s):
  - `tagby-app-2.0/lib/features/campaign/campaign_detail_bloc.dart`
  - `tagby-app-2.0/lib/features/campaign/mission/campaign_mission_bloc.dart`
  - `tagby-app-2.0/lib/features/chatting/chatting_bloc.dart`
  - `tagby-app-2.0/lib/features/main_tab/alarm/alarm_list_screen.dart`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/add_postlink/campaign_add_postlink_bloc.dart`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/add_postlink/request_link_detail_screen.dart`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/management/campaign_mission_management_bloc.dart`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/campaign_pre_post_bloc.dart`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/campaign_pre_post_submitted_bloc.dart`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/screen/exp_mission_management_screen.dart`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/reward/reward_detail_bloc.dart`
- Screen/UI candidate(s):
  - `tagby-app-2.0/lib/features/campaign/campaign_detail_screen.dart#CampaignDetailScreen [route-audit: actual]`
  - `tagby-app-2.0/lib/features/campaign/mission/campaign_mission_screen.dart#CampaignMissionScreen [route-audit: actual]`
  - `tagby-app-2.0/lib/features/main_tab/alarm/alarm_list_screen.dart#AlarmListScreen [route-audit: actual]`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/add_postlink/campaign_add_postlink_screen.dart#CampaignAddPostLinkScreen [route-audit: actual]`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/add_postlink/request_link_detail_screen.dart#RequestLinkDetailScreen [route-audit: actual]`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/management/campaign_mission_management_screen.dart#CampaignMissionManagementScreen [route-audit: actual]`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/management/campaign_mission_management_screen.dart#ExpgCampaignMissionManagementScreen [route-audit: actual]`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/campaign_pre_post_screen.dart#CampaignPrePostScreen [route-audit: actual]`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/campaign_pre_post_submitted_screen.dart#CampaignPrePostSubmittedScreen [route-audit: actual]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `GET /campaign/{pk}/inf`
  - Handler: `CampaignViewSet.get_campaign_info_for_inf`
  - Source: `tagby-api-2.0/tagby_api/views/campaign/campaign.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-app-2.0/lib/features/campaign/campaign_detail_screen.dart#CampaignDetailScreen [route-audit: actual]`
- `tagby-app-2.0/lib/features/campaign/mission/campaign_mission_screen.dart#CampaignMissionScreen [route-audit: actual]`
- `tagby-app-2.0/lib/features/main_tab/alarm/alarm_list_screen.dart#AlarmListScreen [route-audit: actual]`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/add_postlink/campaign_add_postlink_screen.dart#CampaignAddPostLinkScreen [route-audit: actual]`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/add_postlink/request_link_detail_screen.dart#RequestLinkDetailScreen [route-audit: actual]`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/management/campaign_mission_management_screen.dart#CampaignMissionManagementScreen [route-audit: actual]`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/management/campaign_mission_management_screen.dart#ExpgCampaignMissionManagementScreen [route-audit: actual]`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/campaign_pre_post_screen.dart#CampaignPrePostScreen [route-audit: actual]`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/campaign_pre_post_submitted_screen.dart#CampaignPrePostSubmittedScreen [route-audit: actual]`

### App logic impact
- `tagby-app-2.0/lib/data/repository/remote/impl/campaign_repository.dart#getCampaignDetail`
- `tagby-app-2.0/lib/features/campaign/campaign_detail_bloc.dart`
- `tagby-app-2.0/lib/features/campaign/mission/campaign_mission_bloc.dart`
- `tagby-app-2.0/lib/features/chatting/chatting_bloc.dart`
- `tagby-app-2.0/lib/features/main_tab/alarm/alarm_list_screen.dart`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/add_postlink/campaign_add_postlink_bloc.dart`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/add_postlink/request_link_detail_screen.dart`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/management/campaign_mission_management_bloc.dart`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/campaign_pre_post_bloc.dart`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/campaign_pre_post_submitted_bloc.dart`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/screen/exp_mission_management_screen.dart`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/reward/reward_detail_bloc.dart`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/campaign/campaign.py`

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
