# [API] POST /manage/app-widget/{pk}/update

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Manage App Widget {Pk} Update |
| Method | `POST` |
| Path | `/manage/app-widget/{pk}/update` |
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
- API client: `POST axios.update`
- API client file: `tagby-admin-front/src/views/app-widget/item-group/detail/storeModule.js`
- Repository method(s): `update`
- Repository caller(s):
  - `tagby-admin-front/src/views/app-widget/item-group/detail/storeModule.js#update`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/app-widget/item-group/detail/storeModule.js [route-audit: live_depth via app-widget-item-group-detail]`
- Usage status: `used`

### tagby-admin-front
- API client: `POST axios.update`
- API client file: `tagby-admin-front/src/store/tagby/appWidget.js`
- Repository method(s): `update`
- Repository caller(s):
  - `tagby-admin-front/src/store/tagby/appWidget.js#update`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - not discovered
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `POST /manage/app-widget/{pk}/update`
  - Handler: `AppWidgetAdminViewSet.update_app_widget`
  - Source: `tagby-api-2.0/tagby_api/views/admin/app_widget.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-admin-front/src/views/app-widget/item-group/detail/storeModule.js [route-audit: live_depth via app-widget-item-group-detail]`

### App logic impact
- `tagby-admin-front/src/store/tagby/appWidget.js#update`
- `tagby-admin-front/src/views/app-widget/item-group/detail/storeModule.js#update`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/admin/app_widget.py`

### Other provider impact
- not discovered

### Migration/alias signal
- Legacy provider exists; no backend counterpart was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `same-app-flow` | [[apis/API - POST manage banner {idx} update|POST /manage/banner/{idx}/update/]] | Same app repository method |
| `same-app-flow` | [[apis/API - DELETE manage update-content {pk}|DELETE /manage/update-content/{pk}]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
