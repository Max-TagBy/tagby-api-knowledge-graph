---
type: api
method: "GET"
path: "/campaign/inf/joined-list"
state: "declared-but-unused"
domain: "campaign"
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
  - "domain/campaign"
  - "repo/tagby-app-2-0"
  - "repo/tagby-api-2-0"
generated_by: "api_graph_harness"
generated_at: "2026-06-26T02:53:36Z"
---
# [API] GET /campaign/inf/joined-list

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Campaign Inf Joined List |
| Method | `GET` |
| Path | `/campaign/inf/joined-list` |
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
- API client: `GET CampaignsApi.getJoinedCampaigns`
- API client file: `tagby-app-2.0/lib/data/network/api/campaigns_api.dart`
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
- Route: `GET /campaign/inf/joined-list`
  - Handler: `CampaignViewSet.get_applied_campaign_list_for_inf`
  - Source: `tagby-api-2.0/tagby_api/views/campaign/campaign.py`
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
- `tagby-api-2.0/tagby_api/views/campaign/campaign.py`

### Migration/alias signal
- App flow appears migrated or aliased: `GET /campaign/mission/list/inf`.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `migration-counterpart` | [[apis/API - GET campaign mission list inf|GET /campaign/mission/list/inf]] | `migrated-via-app-wrapper` from static migration scan |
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
