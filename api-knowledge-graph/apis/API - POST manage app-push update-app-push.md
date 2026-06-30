# [API] POST /manage/app-push/update-app-push

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Manage App Push Update App Push |
| Method | `POST` |
| Path | `/manage/app-push/update-app-push` |
| Current state | `active-legacy` |
| Used by | `tagby-admin-front` |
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
- [[domains/manage|domain: manage]]
- [[repos/tagby-admin-front|tagby-admin-front]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/manage|domain: manage]] | Endpoint first path segment |
| `repo` | [[repos/tagby-admin-front|tagby-admin-front]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-admin-front
- API client: `POST axiosFrame.updateAppPush`
- API client file: `tagby-admin-front/src/views/template/detail/v4/api.js`
- Repository method(s): `updateAppPush`
- Repository caller(s):
  - `tagby-admin-front/src/views/template/detail/v4/api.js#updateAppPush`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/template/detail/v4/api.js [route-audit: unknown_route via not-mapped]`
- Usage status: `used`

### tagby-admin-front
- API client: `POST axiosFrame.updateAppPush`
- API client file: `tagby-admin-front/src/views/template/detail/v3/storeModule.js`
- Repository method(s): `updateAppPush`
- Repository caller(s):
  - `tagby-admin-front/src/views/template/detail/v3/storeModule.js#updateAppPush`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/template/detail/v3/storeModule.js [route-audit: unknown_route via not-mapped]`
- Usage status: `used`

### tagby-admin-front
- API client: `POST axiosFrame.updateAppPush`
- API client file: `tagby-admin-front/src/views/message/app-push/detail/api.js`
- Repository method(s): `updateAppPush`
- Repository caller(s):
  - `tagby-admin-front/src/views/message/app-push/detail/api.js#updateAppPush`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/message/app-push/detail/api.js [route-audit: live_depth via message-app-push-create]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `POST /manage/app-push/update-app-push`
  - Handler: `AppPushAdminViewSet.update_app_push_obj_obj`
  - Source: `tagby-api-2.0/tagby_api/views/admin/app_push.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-admin-front/src/views/message/app-push/detail/api.js [route-audit: live_depth via message-app-push-create]`
- `tagby-admin-front/src/views/template/detail/v3/storeModule.js [route-audit: unknown_route via not-mapped]`
- `tagby-admin-front/src/views/template/detail/v4/api.js [route-audit: unknown_route via not-mapped]`

### App logic impact
- `tagby-admin-front/src/views/message/app-push/detail/api.js#updateAppPush`
- `tagby-admin-front/src/views/template/detail/v3/storeModule.js#updateAppPush`
- `tagby-admin-front/src/views/template/detail/v4/api.js#updateAppPush`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/admin/app_push.py`

### Other provider impact
- not discovered

### Migration/alias signal
- Legacy provider exists; no backend counterpart was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
