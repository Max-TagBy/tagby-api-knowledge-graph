---
type: api
method: "POST"
path: "/notification/read/inf"
state: "active-backend"
domain: "notification"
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
  - "domain/notification"
  - "repo/tagby-app-2-0"
  - "repo/tagby-backend"
generated_by: "api_graph_harness"
generated_at: "2026-06-26T02:53:36Z"
---
# [API] POST /notification/read/inf

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Notification Read Inf |
| Method | `POST` |
| Path | `/notification/read/inf` |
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
- [[domains/notification|domain: notification]]
- [[repos/tagby-app-2.0|tagby-app-2.0]]
- [[repos/tagby-backend|tagby-backend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/notification|domain: notification]] | Endpoint first path segment |
| `repo` | [[repos/tagby-app-2.0|tagby-app-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-app-2.0
- API client: `POST NotificationApi.readNotification`
- API client file: `tagby-app-2.0/lib/data/network/api/notification_api.dart`
- Repository method(s): `readNotification`
- Repository caller(s):
  - `tagby-app-2.0/lib/data/repository/remote/impl/notification_repository.dart#readNotification`
- Business logic caller(s):
  - `tagby-app-2.0/lib/features/main_tab/alarm/alarm_list_screen.dart`
- Screen/UI candidate(s):
  - `tagby-app-2.0/lib/features/main_tab/alarm/alarm_list_screen.dart#AlarmListScreen [route-audit: actual]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `POST /notification/read/inf`
  - Handler: `read_noti_one_inf`
  - Source: `tagby-backend/application/api/src/endpoint/notification.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-backend`
- Cleanup candidate: `none`

### App screen impact
- `tagby-app-2.0/lib/features/main_tab/alarm/alarm_list_screen.dart#AlarmListScreen [route-audit: actual]`

### App logic impact
- `tagby-app-2.0/lib/data/repository/remote/impl/notification_repository.dart#readNotification`
- `tagby-app-2.0/lib/features/main_tab/alarm/alarm_list_screen.dart`

### Backend impact
- `tagby-backend/application/api/src/endpoint/notification.py`

### Legacy impact
- not discovered

### Migration/alias signal
- Backend provider exists; no exact legacy provider was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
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
