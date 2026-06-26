# [USED BY:tagby-app-2.0] Joined Campaigns

## Read First
<!-- AUTO:DETAILS_START -->
| Field | Value |
| --- | --- |
| API | [[apis/API - GET campaign mission list inf|[API] GET /campaign/mission/list/inf]] |
| ApiPaths | `asyncJoinedCampaigns` -> `/campaign/mission/list/inf` |
| API client | `GET CampaignsAsyncApi.getJoinedCampaigns` |
| API client file | `tagby-app-2.0/lib/data/network/api/campaigns_async_api.dart` |
| Client/Repository methods | `getJoinedCampaigns` |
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
- `tagby-app-2.0/lib/data/repository/remote/impl/campaigns_repository.dart#getJoinedCampaigns`
<!-- AUTO:REPOSITORY_CALLERS_END -->

## Feature Logic Callers
<!-- AUTO:BUSINESS_CALLERS_START -->
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/applied_campaigns_screen.dart`
<!-- AUTO:BUSINESS_CALLERS_END -->

## UI Entrypoints
<!-- AUTO:SCREEN_CANDIDATES_START -->
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/applied_campaigns_screen.dart#AppliedCampaignsChildScreen [route-audit: actual]`
<!-- AUTO:SCREEN_CANDIDATES_END -->
