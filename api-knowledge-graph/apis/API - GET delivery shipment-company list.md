# [API] GET /delivery/shipment-company/list

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Delivery Shipment Company List |
| Method | `GET` |
| Path | `/delivery/shipment-company/list` |
| Current state | `active-legacy` |
| Used by | `tagby-admin-front, tagby-commerce-2.0, tagby-frontend` |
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
- [[domains/delivery|domain: delivery]]
- [[repos/tagby-admin-front|tagby-admin-front]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]
- [[repos/tagby-commerce-2.0|tagby-commerce-2.0]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/delivery|domain: delivery]] | Endpoint first path segment |
| `repo` | [[repos/tagby-admin-front|tagby-admin-front]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-commerce-2.0|tagby-commerce-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-admin-front
- API client: `GET axios.fetchShipmentCompanyList`
- API client file: `tagby-admin-front/src/views/campaign/CampaignStoreModule.js`
- Repository method(s): `fetchShipmentCompanyList`
- Repository caller(s):
  - `tagby-admin-front/src/views/campaign/CampaignStoreModule.js#fetchShipmentCompanyList`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/campaign/CampaignStoreModule.js [route-audit: unknown_route via not-mapped]`
- Usage status: `used`

### tagby-frontend
- API client: `GET axios.getShipmentCompanys`
- API client file: `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Compt/Delivery.vue`
- Repository method(s): `getShipmentCompanys`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Compt/Delivery.vue#getShipmentCompanys`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Compt/Delivery.vue`
- Usage status: `used`

### tagby-frontend
- API client: `GET axios.getShipmentCompanys`
- API client file: `tagby-frontend/apps/tagby/src/components/Campaign/Manage/PurchaseReview/Delivery.vue`
- Repository method(s): `getShipmentCompanys`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Manage/PurchaseReview/Delivery.vue#getShipmentCompanys`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Manage/PurchaseReview/Delivery.vue`
- Usage status: `used`

### tagby-frontend
- API client: `GET axios.getShipmentCompanys`
- API client file: `tagby-frontend/apps/tagby/src/components/Campaign/Manage/SimpleRecruit/Delivery.vue`
- Repository method(s): `getShipmentCompanys`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Manage/SimpleRecruit/Delivery.vue#getShipmentCompanys`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Manage/SimpleRecruit/Delivery.vue`
- Usage status: `used`

### tagby-commerce-2.0
- API client: `GET axios.requestShipmentCompanyList`
- API client file: `tagby-commerce-2.0/src/components/Delivery/Hooks/useSweetTracker.ts`
- Repository method(s): `requestShipmentCompanyList`
- Repository caller(s):
  - `tagby-commerce-2.0/src/components/Delivery/Hooks/useSweetTracker.ts#requestShipmentCompanyList`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-commerce-2.0/src/components/Delivery/Hooks/useSweetTracker.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `GET /delivery/shipment-company/list`
  - Handler: `DeliveryInfoViewset.get_shipment_company_list`
  - Source: `tagby-api-2.0/tagby_api/views/commerce/delivery.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-admin-front/src/views/campaign/CampaignStoreModule.js [route-audit: unknown_route via not-mapped]`
- `tagby-commerce-2.0/src/components/Delivery/Hooks/useSweetTracker.ts`
- `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Compt/Delivery.vue`
- `tagby-frontend/apps/tagby/src/components/Campaign/Manage/PurchaseReview/Delivery.vue`
- `tagby-frontend/apps/tagby/src/components/Campaign/Manage/SimpleRecruit/Delivery.vue`

### App logic impact
- `tagby-admin-front/src/views/campaign/CampaignStoreModule.js#fetchShipmentCompanyList`
- `tagby-commerce-2.0/src/components/Delivery/Hooks/useSweetTracker.ts#requestShipmentCompanyList`
- `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Compt/Delivery.vue#getShipmentCompanys`
- `tagby-frontend/apps/tagby/src/components/Campaign/Manage/PurchaseReview/Delivery.vue#getShipmentCompanys`
- `tagby-frontend/apps/tagby/src/components/Campaign/Manage/SimpleRecruit/Delivery.vue#getShipmentCompanys`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/commerce/delivery.py`

### Other provider impact
- not discovered

### Migration/alias signal
- Legacy provider exists; no backend counterpart was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `same-app-flow` | [[apis/API - GET info shipment_companies|GET /info/shipment_companies]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage compt-re shipment-company-list|GET /manage/compt-re/shipment-company-list]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
