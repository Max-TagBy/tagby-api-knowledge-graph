# [API] POST /posting-confirm/url/register

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Posting Confirm Url Register |
| Method | `POST` |
| Path | `/posting-confirm/url/register` |
| Current state | `active-legacy` |
| Used by | `tagby-app-2.0` |
| Provided by | `tagby-api-2.0` |
| Provider status | `legacy-only` |
| Migration status | `not-started` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `live_or_referenced` |
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/posting-confirm|domain: posting-confirm]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]
- [[repos/tagby-app-2.0|tagby-app-2.0]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/posting-confirm|domain: posting-confirm]] | Endpoint first path segment |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-app-2.0|tagby-app-2.0]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-app-2.0
- API client: `POST CampaignMissionManagementApi.postAddPostLink`
- API client file: `tagby-app-2.0/lib/data/network/api/campaign_mission_management_api.dart`
- Repository method(s): `postAddPostLink`
- Repository caller(s):
  - `tagby-app-2.0/lib/data/repository/remote/impl/campaign_repository.dart#postAddPostLink`
- Business logic caller(s):
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/add_postlink/campaign_add_postlink_bloc.dart`
- Screen/UI candidate(s):
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/add_postlink/campaign_add_postlink_screen.dart#CampaignAddPostLinkScreen [route-audit: app_live_entrypoint]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `POST /posting-confirm/url/register`
  - Handler: `PostingURLInfoViewSet.inf_url_update`
  - Source: `tagby-api-2.0/tagby_api/views/campaign/campaign_manage.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/add_postlink/campaign_add_postlink_screen.dart#CampaignAddPostLinkScreen [route-audit: app_live_entrypoint]`

### App logic impact
- `tagby-app-2.0/lib/data/repository/remote/impl/campaign_repository.dart#postAddPostLink`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/add_postlink/campaign_add_postlink_bloc.dart`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/campaign/campaign_manage.py`

### Other provider impact
- not discovered

### Migration/alias signal
- Legacy provider exists; no backend counterpart was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
