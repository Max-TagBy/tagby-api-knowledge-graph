---
type: api
method: "PUT"
path: "/influencer/profile"
state: "active-backend"
domain: "influencer"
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
  - "domain/influencer"
  - "repo/tagby-app-2-0"
  - "repo/tagby-backend"
generated_by: "api_graph_harness"
generated_at: "2026-06-26T02:53:36Z"
---
# [API] PUT /influencer/profile

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Influencer Profile |
| Method | `PUT` |
| Path | `/influencer/profile` |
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
- [[domains/influencer|domain: influencer]]
- [[repos/tagby-app-2.0|tagby-app-2.0]]
- [[repos/tagby-backend|tagby-backend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/influencer|domain: influencer]] | Endpoint first path segment |
| `repo` | [[repos/tagby-app-2.0|tagby-app-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-app-2.0
- API client: `PUT ProfileAsyncApi.putProfile`
- API client file: `tagby-app-2.0/lib/data/network/api/profile_async_api.dart`
- Repository method(s): `putProfile`
- Repository caller(s):
  - `tagby-app-2.0/lib/data/repository/remote/impl/profile_repository.dart#putProfile`
- Business logic caller(s):
  - `tagby-app-2.0/lib/features/main_tab/my_page/personal_information/bloc/profile_set_bloc.dart`
  - `tagby-app-2.0/lib/features/main_tab/my_page/personal_information/profile_set_screen_legacy.dart`
- Screen/UI candidate(s):
  - not discovered
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `PUT /influencer/profile`
  - Handler: `update_influencer_profile`
  - Source: `tagby-backend/application/api/src/endpoint/user/influencer/__init__.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-backend`
- Cleanup candidate: `none`

### App screen impact
- not discovered

### App logic impact
- `tagby-app-2.0/lib/data/repository/remote/impl/profile_repository.dart#putProfile`
- `tagby-app-2.0/lib/features/main_tab/my_page/personal_information/bloc/profile_set_bloc.dart`
- `tagby-app-2.0/lib/features/main_tab/my_page/personal_information/profile_set_screen_legacy.dart`

### Backend impact
- `tagby-backend/application/api/src/endpoint/user/influencer/__init__.py`

### Legacy impact
- not discovered

### Migration/alias signal
- App flow appears migrated or aliased: `PUT /influencer/profile_update`.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `migration-counterpart` | [[apis/API - PUT influencer profile_update|PUT /influencer/profile_update]] | `migrated-via-app-wrapper` from static migration scan |
| `same-app-flow` | [[apis/API - PUT influencer profile_update|PUT /influencer/profile_update]] | Same app repository method |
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
- Purpose: TODO
- Policy: TODO
- Migration decision: TODO
- Delete decision: TODO
- History: created by api_graph_harness at 2026-06-25T08:53:35Z
