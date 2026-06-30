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
| Client removal review | `mixed_needs_removal_review` |
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/campaign|domain: campaign]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]
- [[repos/tagby-app-2.0|tagby-app-2.0]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/campaign|domain: campaign]] | Endpoint first path segment |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-app-2.0|tagby-app-2.0]] | API is used or provided by this repo |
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
  - `tagby-app-2.0/lib/features/campaign/campaign_detail_screen.dart#CampaignDetailScreen [route-audit: app_live_entrypoint]`
  - `tagby-app-2.0/lib/features/campaign/mission/campaign_mission_screen.dart#CampaignMissionScreen [route-audit: app_live_entrypoint]`
  - `tagby-app-2.0/lib/features/main_tab/alarm/alarm_list_screen.dart#AlarmListScreen [route-audit: app_live_entrypoint]`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/add_postlink/campaign_add_postlink_screen.dart#CampaignAddPostLinkScreen [route-audit: app_live_entrypoint]`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/add_postlink/request_link_detail_screen.dart#RequestLinkDetailScreen [route-audit: app_live_entrypoint]`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/management/campaign_mission_management_screen.dart#CampaignMissionManagementScreen [route-audit: app_live_entrypoint]`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/management/campaign_mission_management_screen.dart#ExpgCampaignMissionManagementScreen [route-audit: app_live_entrypoint]`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/campaign_pre_post_screen.dart#CampaignPrePostScreen [route-audit: app_live_entrypoint]`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/campaign_pre_post_submitted_screen.dart#CampaignPrePostSubmittedScreen [route-audit: app_live_entrypoint]`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/screen/exp_mission_management_screen.dart#ExpMissionManagementScreen [route-audit: app_dead_screen_candidate]`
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
- `tagby-app-2.0/lib/features/campaign/campaign_detail_screen.dart#CampaignDetailScreen [route-audit: app_live_entrypoint]`
- `tagby-app-2.0/lib/features/campaign/mission/campaign_mission_screen.dart#CampaignMissionScreen [route-audit: app_live_entrypoint]`
- `tagby-app-2.0/lib/features/main_tab/alarm/alarm_list_screen.dart#AlarmListScreen [route-audit: app_live_entrypoint]`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/add_postlink/campaign_add_postlink_screen.dart#CampaignAddPostLinkScreen [route-audit: app_live_entrypoint]`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/add_postlink/request_link_detail_screen.dart#RequestLinkDetailScreen [route-audit: app_live_entrypoint]`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/management/campaign_mission_management_screen.dart#CampaignMissionManagementScreen [route-audit: app_live_entrypoint]`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/management/campaign_mission_management_screen.dart#ExpgCampaignMissionManagementScreen [route-audit: app_live_entrypoint]`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/campaign_pre_post_screen.dart#CampaignPrePostScreen [route-audit: app_live_entrypoint]`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/campaign_pre_post_submitted_screen.dart#CampaignPrePostSubmittedScreen [route-audit: app_live_entrypoint]`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/screen/exp_mission_management_screen.dart#ExpMissionManagementScreen [route-audit: app_dead_screen_candidate]`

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

### Other provider impact
- not discovered

### Migration/alias signal
- Legacy provider exists; no backend counterpart was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
