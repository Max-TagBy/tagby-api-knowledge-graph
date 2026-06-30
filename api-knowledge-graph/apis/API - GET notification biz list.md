# [API] GET /notification/biz/list/

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Notification Biz List |
| Method | `GET` |
| Path | `/notification/biz/list/` |
| Current state | `active-legacy` |
| Used by | `tagby-frontend` |
| Provided by | `tagby-api-2.0` |
| Provider status | `legacy-only` |
| Migration status | `not-started` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `unknown_entrypoint` |
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/notification|domain: notification]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/notification|domain: notification]] | Endpoint first path segment |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `GET axios.getNotifications`
- API client file: `tagby-frontend/apps/tagby/src/components/Notification/NotificationCenter.vue`
- Repository method(s): `getNotifications`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Notification/NotificationCenter.vue#getNotifications`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Notification/NotificationCenter.vue`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `ANY /notification/biz/list/`
  - Handler: `get_adv_notification_list`
  - Source: `tagby-api-2.0/tagby_api/config/urls.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/components/Notification/NotificationCenter.vue`

### App logic impact
- `tagby-frontend/apps/tagby/src/components/Notification/NotificationCenter.vue#getNotifications`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/config/urls.py`

### Other provider impact
- not discovered

### Migration/alias signal
- App flow appears migrated or aliased: `GET /notification/list/inf`.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `migration-counterpart` | [[apis/API - GET notification list inf|GET /notification/list/inf]] | `migrated-via-app-wrapper` from static migration scan |
| `same-app-flow` | [[apis/API - GET notification list inf|GET /notification/list/inf]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
