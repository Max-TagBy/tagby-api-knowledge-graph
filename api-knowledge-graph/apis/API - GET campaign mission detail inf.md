---
type: api
method: "GET"
path: "/campaign/mission/detail/inf"
state: "active-backend"
domain: "campaign"
provider_status: "backend-only"
migration_status: "migrated"
cleanup_status: "not-a-cleanup-candidate"
usage_status: "used"
confidence: "confirmed"
repos:
  - "tagby-app-2.0"
  - "tagby-backend"
providers:
  - "tagby-backend"
used_by:
  - "tagby-app-2.0"
tags:
  - "api"
  - "state/active-backend"
  - "domain/campaign"
  - "repo/tagby-app-2-0"
  - "repo/tagby-backend"
generated_by: "api_graph_harness"
generated_at: "2026-06-26T02:53:36Z"
---
# [API] GET /campaign/mission/detail/inf

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Mission Detail |
| Method | `GET` |
| Path | `/campaign/mission/detail/inf` |
| Current state | `active-backend` |
| Used by | `tagby-app-2.0` |
| Provided by | `tagby-backend` |
| Provider status | `backend-only` |
| Migration status | `migrated` |
| Cleanup status | `not-a-cleanup-candidate` |
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/campaign|domain: campaign]]
- [[repos/tagby-app-2.0|tagby-app-2.0]]
- [[repos/tagby-backend|tagby-backend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/campaign|domain: campaign]] | Endpoint first path segment |
| `repo` | [[repos/tagby-app-2.0|tagby-app-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-app-2.0
- API client: `GET CampaignMissionManagementAsyncApi.getCampaignPostingManagement`
- API client file: `tagby-app-2.0/lib/data/network/api/campaign_mission_management_api.dart`
- Repository method(s): `getCampaignPostingManagement`, `getExpgCampaignPostingManagement`
- Repository caller(s):
  - `tagby-app-2.0/lib/data/repository/remote/impl/campaign_repository.dart#getCampaignPostingManagement`
  - `tagby-app-2.0/lib/data/repository/remote/impl/campaign_repository.dart#getExpgCampaignPostingManagement`
- Business logic caller(s):
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/add_postlink/campaign_add_postlink_bloc.dart`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/add_postlink/request_link_detail_screen.dart`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/management/campaign_mission_management_bloc.dart`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/campaign_pre_post_bloc.dart`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/campaign_pre_post_submitted_bloc.dart`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/submit/file_box_code_bloc.dart`
- Screen/UI candidate(s):
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/add_postlink/campaign_add_postlink_screen.dart#CampaignAddPostLinkScreen [route-audit: actual]`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/add_postlink/request_link_detail_screen.dart#RequestLinkDetailScreen [route-audit: actual]`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/management/campaign_mission_management_screen.dart#CampaignMissionManagementScreen [route-audit: actual]`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/management/campaign_mission_management_screen.dart#ExpgCampaignMissionManagementScreen [route-audit: actual]`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/campaign_pre_post_screen.dart#CampaignPrePostScreen [route-audit: actual]`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/campaign_pre_post_submitted_screen.dart#CampaignPrePostSubmittedScreen [route-audit: actual]`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/submit/file_box_code_naver_blog_screen.dart#FileBoxCodeNaverBlogScreen [route-audit: actual]`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/submit/file_box_code_screen.dart#FileBoxCodeScreen [route-audit: actual]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `GET /campaign/mission/detail/inf`
  - Handler: `get_mission_detail_for_inf`
  - Source: `tagby-backend/application/api/src/endpoint/campaign/mission.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-backend`
- Cleanup candidate: `none`

### App screen impact
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/add_postlink/campaign_add_postlink_screen.dart#CampaignAddPostLinkScreen [route-audit: actual]`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/add_postlink/request_link_detail_screen.dart#RequestLinkDetailScreen [route-audit: actual]`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/management/campaign_mission_management_screen.dart#CampaignMissionManagementScreen [route-audit: actual]`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/management/campaign_mission_management_screen.dart#ExpgCampaignMissionManagementScreen [route-audit: actual]`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/campaign_pre_post_screen.dart#CampaignPrePostScreen [route-audit: actual]`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/campaign_pre_post_submitted_screen.dart#CampaignPrePostSubmittedScreen [route-audit: actual]`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/submit/file_box_code_naver_blog_screen.dart#FileBoxCodeNaverBlogScreen [route-audit: actual]`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/submit/file_box_code_screen.dart#FileBoxCodeScreen [route-audit: actual]`

### App logic impact
- `tagby-app-2.0/lib/data/repository/remote/impl/campaign_repository.dart#getCampaignPostingManagement`
- `tagby-app-2.0/lib/data/repository/remote/impl/campaign_repository.dart#getExpgCampaignPostingManagement`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/add_postlink/campaign_add_postlink_bloc.dart`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/add_postlink/request_link_detail_screen.dart`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/management/campaign_mission_management_bloc.dart`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/campaign_pre_post_bloc.dart`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/campaign_pre_post_submitted_bloc.dart`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/submit/file_box_code_bloc.dart`

### Backend impact
- `tagby-backend/application/api/src/endpoint/campaign/mission.py`

### Legacy impact
- not discovered

### Migration/alias signal
- App flow appears migrated or aliased: `GET /posting-confirm/v2/inf/manage`.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `migration-counterpart` | [[apis/API - GET posting-confirm v2 inf manage|GET /posting-confirm/v2/inf/manage]] | `migrated-via-app-wrapper` from static migration scan |
<!-- AUTO:RELATED_APIS_END -->

## Side Effect Watch
<!-- AUTO:SIDE_EFFECT_WATCH_START -->
- [ ] Response field or type changed?
- [ ] App DTO/model parsing affected?
- [ ] Empty/error/loading state affected?
- [ ] Screen-specific behavior affected?
- [ ] Same behavior exists in both `tagby-api-2.0` and `tagby-backend`?
- [ ] Alias or renamed endpoint needs confirmation?
- Provider status: `backend-only`
- Confidence: `confirmed`
<!-- AUTO:SIDE_EFFECT_WATCH_END -->

## Human Notes
- Purpose: TODO - agent draft needed
- Policy: TODO - confirm with owner when behavior changes
- Migration decision: TODO - confirm before moving behavior
- Delete decision: TODO - never delete from static analysis alone
- History: created by api_graph_harness at 2026-06-24T08:28:18Z
