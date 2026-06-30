# [API] POST /campaign-order/download

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Campaign Order Download |
| Method | `POST` |
| Path | `/campaign-order/download` |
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
- [[domains/campaign-order|domain: campaign-order]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/campaign-order|domain: campaign-order]] | Endpoint first path segment |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `POST axios.downloadExcel`
- API client file: `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Compt/Delivery.vue`
- Repository method(s): `downloadExcel`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Compt/Delivery.vue#downloadExcel`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Compt/Delivery.vue`
- Usage status: `used`

### tagby-frontend
- API client: `POST axios.downloadExcel`
- API client file: `tagby-frontend/apps/tagby/src/components/Campaign/Manage/PurchaseReview/Delivery.vue`
- Repository method(s): `downloadExcel`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Manage/PurchaseReview/Delivery.vue#downloadExcel`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Manage/PurchaseReview/Delivery.vue`
- Usage status: `used`

### tagby-frontend
- API client: `POST axios.downloadExcel`
- API client file: `tagby-frontend/apps/tagby/src/components/Campaign/Manage/SimpleRecruit/Delivery.vue`
- Repository method(s): `downloadExcel`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Manage/SimpleRecruit/Delivery.vue#downloadExcel`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Manage/SimpleRecruit/Delivery.vue`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `POST /campaign-order/download`
  - Handler: `CampaignOrderInfoViewSet.download_order_list`
  - Source: `tagby-api-2.0/tagby_api/views/campaign/campaign_manage.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Compt/Delivery.vue`
- `tagby-frontend/apps/tagby/src/components/Campaign/Manage/PurchaseReview/Delivery.vue`
- `tagby-frontend/apps/tagby/src/components/Campaign/Manage/SimpleRecruit/Delivery.vue`

### App logic impact
- `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Compt/Delivery.vue#downloadExcel`
- `tagby-frontend/apps/tagby/src/components/Campaign/Manage/PurchaseReview/Delivery.vue#downloadExcel`
- `tagby-frontend/apps/tagby/src/components/Campaign/Manage/SimpleRecruit/Delivery.vue#downloadExcel`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/campaign/campaign_manage.py`

### Other provider impact
- not discovered

### Migration/alias signal
- App flow appears migrated or aliased: `POST /offerwall/adm/settlements/download`.
- App flow appears migrated or aliased: `GET /point/exchange/excel/adm`.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `migration-counterpart` | [[apis/API - POST offerwall adm settlements download|POST /offerwall/adm/settlements/download]] | `migrated-via-app-wrapper` from static migration scan |
| `migration-counterpart` | [[apis/API - GET point exchange excel adm|GET /point/exchange/excel/adm]] | `migrated-via-app-wrapper` from static migration scan |
| `same-app-flow` | [[apis/API - POST manage order-re download-excel|POST /manage/order-re/download-excel]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage receipt excel|GET /manage/receipt/excel]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST offerwall adm settlements download|POST /offerwall/adm/settlements/download]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET point exchange excel adm|GET /point/exchange/excel/adm]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET posting-confirm estimate download|GET /posting-confirm/estimate/download]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
