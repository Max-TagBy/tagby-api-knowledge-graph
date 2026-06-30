# [API] GET /alert/unread-count/inf

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Alert Unread Count Inf |
| Method | `GET` |
| Path | `/alert/unread-count/inf` |
| Current state | `active-provider` |
| Used by | `tagby-app-2.0` |
| Provided by | `tagby-async-2.0, tagby-backend` |
| Provider status | `multi-provider` |
| Migration status | `mapped` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `unknown_entrypoint` |
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/alert|domain: alert]]
- [[repos/tagby-app-2.0|tagby-app-2.0]]
- [[repos/tagby-async-2.0|tagby-async-2.0]]
- [[repos/tagby-backend|tagby-backend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/alert|domain: alert]] | Endpoint first path segment |
| `repo` | [[repos/tagby-app-2.0|tagby-app-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-async-2.0|tagby-async-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-app-2.0
- API client: `GET NotificationApi.unReadNotification`
- API client file: `tagby-app-2.0/lib/data/network/api/notification_api.dart`
- Repository method(s): `unReadNotification`
- Repository caller(s):
  - `tagby-app-2.0/lib/data/repository/remote/impl/notification_repository.dart#unReadNotification`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - not discovered
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `GET /alert/unread-count/inf`
  - Handler: `inf_unread_alert_count`
  - Source: `tagby-backend/application/api/src/endpoint/alert.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered

### tagby-async-2.0
- Route: `GET /alert/unread-count/inf`
  - Handler: `inf_unread_alert_count`
  - Source: `tagby-async-2.0/src/endpoint/alert.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-provider`
- Cleanup candidate: `none`

### App screen impact
- not discovered

### App logic impact
- `tagby-app-2.0/lib/data/repository/remote/impl/notification_repository.dart#unReadNotification`

### Backend impact
- `tagby-backend/application/api/src/endpoint/alert.py`

### Legacy impact
- not discovered

### Other provider impact
- `tagby-async-2.0/src/endpoint/alert.py`

### Migration/alias signal
- Backend provider exists; no exact legacy provider was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
