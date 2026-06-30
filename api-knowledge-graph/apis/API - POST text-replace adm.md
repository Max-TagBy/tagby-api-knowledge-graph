# [API] POST /text-replace/adm

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Text Replace Adm |
| Method | `POST` |
| Path | `/text-replace/adm` |
| Current state | `active-backend` |
| Used by | `tagby-admin-front` |
| Provided by | `tagby-backend` |
| Provider status | `backend-only` |
| Migration status | `migrated` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `live_or_referenced` |
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/text-replace|domain: text-replace]]
- [[repos/tagby-admin-front|tagby-admin-front]]
- [[repos/tagby-backend|tagby-backend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/text-replace|domain: text-replace]] | Endpoint first path segment |
| `repo` | [[repos/tagby-admin-front|tagby-admin-front]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-admin-front
- API client: `POST asyncV2Api.triggerWorkflowDispatch`
- API client file: `tagby-admin-front/src/views/text-replace/composables/useTextReplaceApi.js`
- Repository method(s): `triggerWorkflowDispatch`
- Repository caller(s):
  - `tagby-admin-front/src/views/text-replace/composables/useTextReplaceApi.js#triggerWorkflowDispatch`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/text-replace/composables/useTextReplaceApi.js [route-audit: live_direct via text-replace]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `POST /text-replace/adm`
  - Handler: `trigger_text_replace`
  - Source: `tagby-backend/application/api/src/endpoint/text_replace.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-backend`
- Cleanup candidate: `none`

### App screen impact
- `tagby-admin-front/src/views/text-replace/composables/useTextReplaceApi.js [route-audit: live_direct via text-replace]`

### App logic impact
- `tagby-admin-front/src/views/text-replace/composables/useTextReplaceApi.js#triggerWorkflowDispatch`

### Backend impact
- `tagby-backend/application/api/src/endpoint/text_replace.py`

### Legacy impact
- not discovered

### Other provider impact
- not discovered

### Migration/alias signal
- Backend provider exists; no exact legacy provider was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
