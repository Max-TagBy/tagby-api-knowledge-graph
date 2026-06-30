# [API] GET /commerce/myshop/info

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Commerce Myshop Info |
| Method | `GET` |
| Path | `/commerce/myshop/info` |
| Current state | `active-backend` |
| Used by | `tagby-commerce-2.0` |
| Provided by | `tagby-backend` |
| Provider status | `backend-only` |
| Migration status | `migrated` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `unknown_entrypoint` |
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/commerce|domain: commerce]]
- [[repos/tagby-backend|tagby-backend]]
- [[repos/tagby-commerce-2.0|tagby-commerce-2.0]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/commerce|domain: commerce]] | Endpoint first path segment |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-commerce-2.0|tagby-commerce-2.0]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-commerce-2.0
- API client: `GET fastAxios.requestShopInfo`
- API client file: `tagby-commerce-2.0/src/components/Shop/Hooks/requestShopInfo.ts`
- Repository method(s): `requestShopInfo`
- Repository caller(s):
  - `tagby-commerce-2.0/src/components/Shop/Hooks/requestShopInfo.ts#requestShopInfo`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-commerce-2.0/src/components/Shop/Hooks/requestShopInfo.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `GET /commerce/myshop/info`
  - Handler: `get_myshop_info`
  - Source: `tagby-backend/application/api/src/endpoint/commerce/myshop.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-backend`
- Cleanup candidate: `none`

### App screen impact
- `tagby-commerce-2.0/src/components/Shop/Hooks/requestShopInfo.ts`

### App logic impact
- `tagby-commerce-2.0/src/components/Shop/Hooks/requestShopInfo.ts#requestShopInfo`

### Backend impact
- `tagby-backend/application/api/src/endpoint/commerce/myshop.py`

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
