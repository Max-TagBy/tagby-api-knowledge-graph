# [API] GET /notification/list/inf

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Notification List Inf |
| Method | `GET` |
| Path | `/notification/list/inf` |
| Current state | `active-provider` |
| Used by | `tagby-app-2.0` |
| Provided by | `tagby-async-2.0, tagby-backend` |
| Provider status | `multi-provider` |
| Migration status | `mapped` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `live_or_referenced` |
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/notification|domain: notification]]
- [[repos/tagby-app-2.0|tagby-app-2.0]]
- [[repos/tagby-async-2.0|tagby-async-2.0]]
- [[repos/tagby-backend|tagby-backend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/notification|domain: notification]] | Endpoint first path segment |
| `repo` | [[repos/tagby-app-2.0|tagby-app-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-async-2.0|tagby-async-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-app-2.0
- API client: `GET NotificationApi.getNotifications`
- API client file: `tagby-app-2.0/lib/data/network/api/notification_api.dart`
- Repository method(s): `getNotifications`
- Repository caller(s):
  - `tagby-app-2.0/lib/data/repository/remote/impl/notification_repository.dart#getNotifications`
- Business logic caller(s):
  - `tagby-app-2.0/lib/features/main_tab/alarm/alarm_list_screen.dart`
- Screen/UI candidate(s):
  - `tagby-app-2.0/lib/features/main_tab/alarm/alarm_list_screen.dart#AlarmListScreen [route-audit: app_live_entrypoint]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `GET /notification/list/inf`
  - Handler: `inf_noti_list`
  - Source: `tagby-backend/application/api/src/endpoint/notification.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered

### tagby-async-2.0
- Route: `GET /notification/list/inf`
  - Handler: `inf_noti_list`
  - Source: `tagby-async-2.0/src/endpoint/notification.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-provider`
- Cleanup candidate: `none`

### App screen impact
- `tagby-app-2.0/lib/features/main_tab/alarm/alarm_list_screen.dart#AlarmListScreen [route-audit: app_live_entrypoint]`

### App logic impact
- `tagby-app-2.0/lib/data/repository/remote/impl/notification_repository.dart#getNotifications`
- `tagby-app-2.0/lib/features/main_tab/alarm/alarm_list_screen.dart`

### Backend impact
- `tagby-backend/application/api/src/endpoint/notification.py`

### Legacy impact
- not discovered

### Other provider impact
- `tagby-async-2.0/src/endpoint/notification.py`

### Migration/alias signal
- App flow appears migrated or aliased: `GET /notification/biz/list/`.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `migration-counterpart` | [[apis/API - GET notification biz list|GET /notification/biz/list/]] | `migrated-via-app-wrapper` from static migration scan |
| `same-app-flow` | [[apis/API - GET notification biz list|GET /notification/biz/list/]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
