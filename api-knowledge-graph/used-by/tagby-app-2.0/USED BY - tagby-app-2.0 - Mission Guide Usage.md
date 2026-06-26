# [USED BY:tagby-app-2.0] Mission Guide Usage

## Read First
<!-- AUTO:DETAILS_START -->
| Field | Value |
| --- | --- |
| API | [[apis/API - GET campaign-guide list inf|[API] GET /campaign-guide/list/inf]] |
| ApiPaths | `campaignMissionGuide` -> `/campaign-guide/list/inf/` |
| API client | `GET CampaignMissionManagementApi.getMissionGuide` |
| API client file | `tagby-app-2.0/lib/data/network/api/campaign_mission_management_api.dart` |
| Client/Repository methods | `getMissionGuide` |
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
- `tagby-app-2.0/lib/data/repository/remote/impl/campaign_repository.dart#getMissionGuide`
<!-- AUTO:REPOSITORY_CALLERS_END -->

## Feature Logic Callers
<!-- AUTO:BUSINESS_CALLERS_START -->
- `tagby-app-2.0/lib/features/campaign/campaign_detail_bloc.dart`
- `tagby-app-2.0/lib/features/campaign/mission/campaign_mission_bloc.dart`
<!-- AUTO:BUSINESS_CALLERS_END -->

## UI Entrypoints
<!-- AUTO:SCREEN_CANDIDATES_START -->
- `tagby-app-2.0/lib/features/campaign/campaign_detail_screen.dart#CampaignDetailScreen [route-audit: actual]`
- `tagby-app-2.0/lib/features/campaign/mission/campaign_mission_screen.dart#CampaignMissionScreen [route-audit: actual]`
<!-- AUTO:SCREEN_CANDIDATES_END -->
