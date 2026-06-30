# [API] GET /campaign/inf/list

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Campaign Inf List |
| Method | `GET` |
| Path | `/campaign/inf/list` |
| Current state | `active-legacy` |
| Used by | `tagby-app-2.0` |
| Provided by | `tagby-api-2.0` |
| Provider status | `legacy-only` |
| Migration status | `not-started` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `needs_removal_review` |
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
- API client: `GET CampaignsApi.getCampaigns`
- API client file: `tagby-app-2.0/lib/data/network/api/campaigns_api.dart`
- Repository method(s): `getCampaigns`
- Repository caller(s):
  - `tagby-app-2.0/lib/data/repository/remote/impl/campaigns_repository.dart#getCampaigns`
- Business logic caller(s):
  - `tagby-app-2.0/lib/features/main_tab/browse_page/tab/browse_child_bloc.dart`
- Screen/UI candidate(s):
  - `tagby-app-2.0/lib/features/main_tab/browse_page/tab/browse_child_screen.dart#BrowseChildScreen [route-audit: app_dead_screen_candidate]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `GET /campaign/inf/list`
  - Handler: `CampaignViewSet.get_all_campaign_list`
  - Source: `tagby-api-2.0/tagby_api/views/campaign/campaign.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-app-2.0/lib/features/main_tab/browse_page/tab/browse_child_screen.dart#BrowseChildScreen [route-audit: app_dead_screen_candidate]`

### App logic impact
- `tagby-app-2.0/lib/data/repository/remote/impl/campaigns_repository.dart#getCampaigns`
- `tagby-app-2.0/lib/features/main_tab/browse_page/tab/browse_child_bloc.dart`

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
