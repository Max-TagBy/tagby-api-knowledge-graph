# [API] GET /manage/compt/{pk}/screenshot-job

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Manage Compt {Pk} Screenshot Job |
| Method | `GET` |
| Path | `/manage/compt/{pk}/screenshot-job` |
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
- API client: `GET axios.fetchScreenshotJobList`
- API client file: `tagby-admin-front/src/store/tagby/compt.js`
- Repository method(s): `fetchScreenshotJobList`
- Repository caller(s):
  - `tagby-admin-front/src/store/tagby/compt.js#fetchScreenshotJobList`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - not discovered
- Usage status: `used`

### tagby-admin-front
- API client: `POST axios.addScreenshotJob`
- API client file: `tagby-admin-front/src/store/tagby/compt.js`
- Repository method(s): `addScreenshotJob`
- Repository caller(s):
  - `tagby-admin-front/src/store/tagby/compt.js#addScreenshotJob`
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
- Route: `GET,POST /manage/compt/{pk}/screenshot-job`
  - Handler: `ComptAdminViewSet.screenshot_job`
  - Source: `tagby-api-2.0/tagby_api/views/admin/compt.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- not discovered

### App logic impact
- `tagby-admin-front/src/store/tagby/compt.js#addScreenshotJob`
- `tagby-admin-front/src/store/tagby/compt.js#fetchScreenshotJobList`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/admin/compt.py`

### Other provider impact
- not discovered

### Migration/alias signal
- Legacy provider exists; no backend counterpart was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `same-app-flow` | [[apis/API - POST manage compt-re add-screenshot-job|POST /manage/compt-re/add-screenshot-job]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage compt-re screenshot-job-list|GET /manage/compt-re/screenshot-job-list]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
