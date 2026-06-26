# [USED BY:tagby-app-2.0] Mission Detail Usage

## Read First
<!-- AUTO:DETAILS_START -->
| Field | Value |
| --- | --- |
| API | [[apis/API - GET campaign mission detail inf|[API] GET /campaign/mission/detail/inf]] |
| ApiPaths | `campaignMissionDetailInf` -> `/campaign/mission/detail/inf` |
| API client | `GET CampaignMissionManagementAsyncApi.getCampaignPostingManagement` |
| API client file | `tagby-app-2.0/lib/data/network/api/campaign_mission_management_api.dart` |
| Client/Repository methods | `getCampaignPostingManagement`, `getExpgCampaignPostingManagement` |
| Screen audit | `tagby-app-2.0/docs/route-exposure-audit-2026-06-24.md` |
| Usage status | `used` |
| Confidence | `confirmed` |
<!-- AUTO:DETAILS_END -->

## Human Notes
- Role: TODO - agent draft needed
- Screen confirmation: TODO
- History: created by api_graph_harness at 2026-06-25T07:02:54Z

## Client/Repository Callers
<!-- AUTO:REPOSITORY_CALLERS_START -->
- `tagby-app-2.0/lib/data/repository/remote/impl/campaign_repository.dart#getCampaignPostingManagement`
- `tagby-app-2.0/lib/data/repository/remote/impl/campaign_repository.dart#getExpgCampaignPostingManagement`
<!-- AUTO:REPOSITORY_CALLERS_END -->

## Feature Logic Callers
<!-- AUTO:BUSINESS_CALLERS_START -->
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/add_postlink/campaign_add_postlink_bloc.dart`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/add_postlink/request_link_detail_screen.dart`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/management/campaign_mission_management_bloc.dart`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/campaign_pre_post_bloc.dart`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/campaign_pre_post_submitted_bloc.dart`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/submit/file_box_code_bloc.dart`
<!-- AUTO:BUSINESS_CALLERS_END -->

## UI Entrypoints
<!-- AUTO:SCREEN_CANDIDATES_START -->
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/add_postlink/campaign_add_postlink_screen.dart#CampaignAddPostLinkScreen [route-audit: actual]`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/add_postlink/request_link_detail_screen.dart#RequestLinkDetailScreen [route-audit: actual]`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/management/campaign_mission_management_screen.dart#CampaignMissionManagementScreen [route-audit: actual]`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/management/campaign_mission_management_screen.dart#ExpgCampaignMissionManagementScreen [route-audit: actual]`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/campaign_pre_post_screen.dart#CampaignPrePostScreen [route-audit: actual]`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/campaign_pre_post_submitted_screen.dart#CampaignPrePostSubmittedScreen [route-audit: actual]`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/submit/file_box_code_naver_blog_screen.dart#FileBoxCodeNaverBlogScreen [route-audit: actual]`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/submit/file_box_code_screen.dart#FileBoxCodeScreen [route-audit: actual]`
<!-- AUTO:SCREEN_CANDIDATES_END -->
