# [API] GET /posting-confirm/v2/inf/manage

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Posting Manage |
| Method | `GET` |
| Path | `/posting-confirm/v2/inf/manage` |
| Current state | `declared-but-unused` |
| Used by | `tagby-app-2.0` |
| Provided by | `tagby-api-2.0` |
| Provider status | `legacy-only` |
| Migration status | `not-started` |
| Cleanup status | `cleanup-review` |
| Client removal review | `unknown_entrypoint` |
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
- API client: `GET CampaignApi.getCampaignPostingManagement`
- API client file: `tagby-app-2.0/lib/data/network/api/campaign_api.dart`
- Repository method(s): `not discovered`
- Repository caller(s):
  - not discovered
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - not discovered
- Usage status: `declared-only`

### tagby-app-2.0
- API client: `GET CampaignMissionManagementApi.getExpgCampaignPostingManagement`
- API client file: `tagby-app-2.0/lib/data/network/api/campaign_mission_management_api.dart`
- Repository method(s): `not discovered`
- Repository caller(s):
  - not discovered
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - not discovered
- Usage status: `declared-only`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `GET /posting-confirm/v2/inf/manage`
  - Handler: `PostingURLInfoViewSetV2.get_compt_campaign_inf_mission_info`
  - Source: `tagby-api-2.0/tagby_api/views/campaign/new_campaign_manage.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `declared-but-unused`
- Cleanup candidate: `review`

### App screen impact
- not discovered

### App logic impact
- not discovered

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/campaign/new_campaign_manage.py`

### Other provider impact
- not discovered

### Migration/alias signal
- App flow appears migrated or aliased: `GET /campaign/mission/detail/inf`.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `migration-counterpart` | [[apis/API - GET campaign mission detail inf|GET /campaign/mission/detail/inf]] | `migrated-via-app-wrapper` from static migration scan |
<!-- AUTO:RELATED_APIS_END -->
