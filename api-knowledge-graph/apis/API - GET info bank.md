# [API] GET /info/bank

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Info Bank |
| Method | `GET` |
| Path | `/info/bank` |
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
- [[domains/info|domain: info]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]
- [[repos/tagby-commerce-2.0|tagby-commerce-2.0]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/info|domain: info]] | Endpoint first path segment |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-commerce-2.0|tagby-commerce-2.0]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-commerce-2.0
- API client: `GET axios.requestBankInfo`
- API client file: `tagby-commerce-2.0/src/components/Order/Hooks/requestBankInfo.ts`
- Repository method(s): `requestBankInfo`
- Repository caller(s):
  - `tagby-commerce-2.0/src/components/Order/Hooks/requestBankInfo.ts#requestBankInfo`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-commerce-2.0/src/components/Order/Hooks/requestBankInfo.ts`
- Usage status: `used`

### tagby-commerce-2.0
- API client: `GET axios.requestBankInfo`
- API client file: `tagby-commerce-2.0/src/views/OrderResult.vue`
- Repository method(s): `requestBankInfo`
- Repository caller(s):
  - `tagby-commerce-2.0/src/views/OrderResult.vue#requestBankInfo`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-commerce-2.0/src/views/OrderResult.vue`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `GET /info/bank`
  - Handler: `InfoViewSet.bank_data`
  - Source: `tagby-api-2.0/tagby_api/views/info.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-commerce-2.0/src/components/Order/Hooks/requestBankInfo.ts`
- `tagby-commerce-2.0/src/views/OrderResult.vue`

### App logic impact
- `tagby-commerce-2.0/src/components/Order/Hooks/requestBankInfo.ts#requestBankInfo`
- `tagby-commerce-2.0/src/views/OrderResult.vue#requestBankInfo`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/info.py`

### Other provider impact
- not discovered

### Migration/alias signal
- Legacy provider exists; no backend counterpart was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
