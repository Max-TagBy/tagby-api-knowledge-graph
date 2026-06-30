# [API] GET /posting-confirm/v2/estimate

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Posting Confirm V2 Estimate |
| Method | `GET` |
| Path | `/posting-confirm/v2/estimate` |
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
- [[domains/posting-confirm|domain: posting-confirm]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/posting-confirm|domain: posting-confirm]] | Endpoint first path segment |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `GET axios.initCalculateData`
- API client file: `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Compt/Calculate.vue`
- Repository method(s): `initCalculateData`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Compt/Calculate.vue#initCalculateData`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Compt/Calculate.vue`
- Usage status: `used`

### tagby-frontend
- API client: `GET axios.initCalculateData`
- API client file: `tagby-frontend/apps/tagby/src/components/Campaign/Manage/PurchaseReview/Calculate.vue`
- Repository method(s): `initCalculateData`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Manage/PurchaseReview/Calculate.vue#initCalculateData`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Manage/PurchaseReview/Calculate.vue`
- Usage status: `used`

### tagby-frontend
- API client: `GET axios.initCalculateData`
- API client file: `tagby-frontend/apps/tagby/src/components/Campaign/Manage/SimpleRecruit/Calculate.vue`
- Repository method(s): `initCalculateData`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Manage/SimpleRecruit/Calculate.vue#initCalculateData`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Manage/SimpleRecruit/Calculate.vue`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `GET /posting-confirm/v2/estimate`
  - Handler: `PostingURLInfoViewSet.get_estimated_list_v2`
  - Source: `tagby-api-2.0/tagby_api/views/campaign/campaign_manage.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Compt/Calculate.vue`
- `tagby-frontend/apps/tagby/src/components/Campaign/Manage/PurchaseReview/Calculate.vue`
- `tagby-frontend/apps/tagby/src/components/Campaign/Manage/SimpleRecruit/Calculate.vue`

### App logic impact
- `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Compt/Calculate.vue#initCalculateData`
- `tagby-frontend/apps/tagby/src/components/Campaign/Manage/PurchaseReview/Calculate.vue#initCalculateData`
- `tagby-frontend/apps/tagby/src/components/Campaign/Manage/SimpleRecruit/Calculate.vue#initCalculateData`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/campaign/campaign_manage.py`

### Other provider impact
- not discovered

### Migration/alias signal
- Legacy provider exists; no backend counterpart was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
