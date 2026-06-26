---
type: api
method: "GET"
path: "/posting-confirm/v2/inf/manage"
state: "declared-but-unused"
domain: "posting-confirm"
provider_status: "legacy-only"
migration_status: "not-started"
cleanup_status: "cleanup-review"
usage_status: "declared-only"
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
  - "state/declared-but-unused"
  - "domain/posting-confirm"
  - "repo/tagby-app-2-0"
  - "repo/tagby-api-2-0"
generated_by: "api_graph_harness"
generated_at: "2026-06-26T02:53:36Z"
---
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
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/posting-confirm|domain: posting-confirm]]
- [[repos/tagby-app-2.0|tagby-app-2.0]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/posting-confirm|domain: posting-confirm]] | Endpoint first path segment |
| `repo` | [[repos/tagby-app-2.0|tagby-app-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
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

### Migration/alias signal
- App flow appears migrated or aliased: `GET /campaign/mission/detail/inf`.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `migration-counterpart` | [[apis/API - GET campaign mission detail inf|GET /campaign/mission/detail/inf]] | `migrated-via-app-wrapper` from static migration scan |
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
- Purpose: TODO - agent draft needed
- Policy: TODO - confirm with owner when behavior changes
- Migration decision: TODO - confirm before moving behavior
- Delete decision: TODO - never delete from static analysis alone
- History: created by api_graph_harness at 2026-06-24T08:28:18Z
