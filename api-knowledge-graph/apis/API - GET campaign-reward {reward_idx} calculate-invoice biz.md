# [API] GET /campaign-reward/{reward_idx}/calculate-invoice/biz

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Campaign Reward {Reward Idx} Calculate Invoice Biz |
| Method | `GET` |
| Path | `/campaign-reward/{reward_idx}/calculate-invoice/biz` |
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
- [[domains/campaign-reward|domain: campaign-reward]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/campaign-reward|domain: campaign-reward]] | Endpoint first path segment |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `GET fastApi.handleShippingFeeBlur`
- API client file: `tagby-frontend/apps/tagby/src/components/Campaign/create/purchase-review/draft/DraftFormCampaignDetail.vue`
- Repository method(s): `handleShippingFeeBlur`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/create/purchase-review/draft/DraftFormCampaignDetail.vue#handleShippingFeeBlur`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/create/purchase-review/draft/DraftFormCampaignDetail.vue`
- Usage status: `used`

### tagby-frontend
- API client: `GET fastApi.formatNumber`
- API client file: `tagby-frontend/apps/tagby/src/components/Campaign/create/purchase-review/recruiting/RecruitingFormCampaignDetail.vue`
- Repository method(s): `formatNumber`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/create/purchase-review/recruiting/RecruitingFormCampaignDetail.vue#formatNumber`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/create/purchase-review/recruiting/RecruitingFormCampaignDetail.vue`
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
- `tagby-frontend/apps/tagby/src/components/Campaign/create/purchase-review/draft/DraftFormCampaignDetail.vue`
- `tagby-frontend/apps/tagby/src/components/Campaign/create/purchase-review/recruiting/RecruitingFormCampaignDetail.vue`

### App logic impact
- `tagby-frontend/apps/tagby/src/components/Campaign/create/purchase-review/draft/DraftFormCampaignDetail.vue#handleShippingFeeBlur`
- `tagby-frontend/apps/tagby/src/components/Campaign/create/purchase-review/recruiting/RecruitingFormCampaignDetail.vue#formatNumber`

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
