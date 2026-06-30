# [API] POST /commerce/auth/code-verify/shp

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Commerce Auth Code Verify Shp |
| Method | `POST` |
| Path | `/commerce/auth/code-verify/shp` |
| Current state | `active-legacy` |
| Used by | `tagby-commerce-2.0` |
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
- [[domains/commerce|domain: commerce]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]
- [[repos/tagby-commerce-2.0|tagby-commerce-2.0]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/commerce|domain: commerce]] | Endpoint first path segment |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-commerce-2.0|tagby-commerce-2.0]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-commerce-2.0
- API client: `POST axios.requestAuthCode`
- API client file: `tagby-commerce-2.0/src/api/order/index.ts`
- Repository method(s): `requestAuthCode`
- Repository caller(s):
  - `tagby-commerce-2.0/src/api/order/index.ts#requestAuthCode`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-commerce-2.0/src/api/order/index.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `POST /commerce/auth/code-verify/shp`
  - Handler: `CommerceAuthViewSet.verify_code_phone_and_issue_token`
  - Source: `tagby-api-2.0/tagby_api/views/commerce/auth.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-commerce-2.0/src/api/order/index.ts`

### App logic impact
- `tagby-commerce-2.0/src/api/order/index.ts#requestAuthCode`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/commerce/auth.py`

### Other provider impact
- not discovered

### Migration/alias signal
- Legacy provider exists; no backend counterpart was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `same-app-flow` | [[apis/API - POST commerce auth code-issue shp|POST /commerce/auth/code-issue/shp]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
