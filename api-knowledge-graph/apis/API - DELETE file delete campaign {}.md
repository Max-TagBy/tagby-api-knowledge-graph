# [API] DELETE /file/delete/campaign/{}/

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | File Delete Campaign {} |
| Method | `DELETE` |
| Path | `/file/delete/campaign/{}/` |
| Current state | `used` |
| Used by | `tagby-frontend` |
| Provided by | `not discovered` |
| Provider status | `app-only` |
| Migration status | `missing-provider` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `unknown_entrypoint` |
| Confidence | `likely` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/file|domain: file]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/file|domain: file]] | Endpoint first path segment |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `DELETE axios.deleteTempGuide`
- API client file: `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Compt/Guide.vue`
- Repository method(s): `deleteTempGuide`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Compt/Guide.vue#deleteTempGuide`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Compt/Guide.vue`
- Usage status: `used`

### tagby-frontend
- API client: `DELETE axios.deleteTempGuide`
- API client file: `tagby-frontend/apps/tagby/src/components/Campaign/Manage/PurchaseReview/Guide.vue`
- Repository method(s): `deleteTempGuide`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Manage/PurchaseReview/Guide.vue#deleteTempGuide`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Manage/PurchaseReview/Guide.vue`
- Usage status: `used`

### tagby-frontend
- API client: `DELETE axios.deleteTempGuide`
- API client file: `tagby-frontend/apps/tagby/src/components/Campaign/Manage/SimpleRecruit/Guide.vue`
- Repository method(s): `deleteTempGuide`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Manage/SimpleRecruit/Guide.vue#deleteTempGuide`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Manage/SimpleRecruit/Guide.vue`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- not discovered
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `used`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Compt/Guide.vue`
- `tagby-frontend/apps/tagby/src/components/Campaign/Manage/PurchaseReview/Guide.vue`
- `tagby-frontend/apps/tagby/src/components/Campaign/Manage/SimpleRecruit/Guide.vue`

### App logic impact
- `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Compt/Guide.vue#deleteTempGuide`
- `tagby-frontend/apps/tagby/src/components/Campaign/Manage/PurchaseReview/Guide.vue#deleteTempGuide`
- `tagby-frontend/apps/tagby/src/components/Campaign/Manage/SimpleRecruit/Guide.vue#deleteTempGuide`

### Backend impact
- not discovered

### Legacy impact
- not discovered

### Other provider impact
- not discovered

### Migration/alias signal
- No migration or alias signal discovered.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
