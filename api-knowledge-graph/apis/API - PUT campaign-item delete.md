# [API] PUT /campaign-item/delete

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Campaign Item Delete |
| Method | `PUT` |
| Path | `/campaign-item/delete` |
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
- [[domains/campaign-item|domain: campaign-item]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/campaign-item|domain: campaign-item]] | Endpoint first path segment |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `PUT axios.completeSelect`
- API client file: `tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/Compt/SelectRewardModal.vue`
- Repository method(s): `completeSelect`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/Compt/SelectRewardModal.vue#completeSelect`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/Compt/SelectRewardModal.vue`
- Usage status: `used`

### tagby-frontend
- API client: `PUT axios.deleteItem`
- API client file: `tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/Question/ItemReward.vue`
- Repository method(s): `deleteItem`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/Question/ItemReward.vue#deleteItem`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/Question/ItemReward.vue`
- Usage status: `used`

### tagby-frontend
- API client: `PUT axios.deleteItem`
- API client file: `tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/SimpleRecruit/Question/ItemReward.vue`
- Repository method(s): `deleteItem`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/SimpleRecruit/Question/ItemReward.vue#deleteItem`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/SimpleRecruit/Question/ItemReward.vue`
- Usage status: `used`

### tagby-frontend
- API client: `PUT axios.completeSelect`
- API client file: `tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/SimpleRecruit/SelectRewardModal.vue`
- Repository method(s): `completeSelect`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/SimpleRecruit/SelectRewardModal.vue#completeSelect`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/SimpleRecruit/SelectRewardModal.vue`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `PUT /campaign-item/delete`
  - Handler: `CampaignItemViewSet.delete_campaign_item`
  - Source: `tagby-api-2.0/tagby_api/views/campaign/campaign.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/Compt/SelectRewardModal.vue`
- `tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/Question/ItemReward.vue`
- `tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/SimpleRecruit/Question/ItemReward.vue`
- `tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/SimpleRecruit/SelectRewardModal.vue`

### App logic impact
- `tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/Compt/SelectRewardModal.vue#completeSelect`
- `tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/Question/ItemReward.vue#deleteItem`
- `tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/SimpleRecruit/Question/ItemReward.vue#deleteItem`
- `tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/SimpleRecruit/SelectRewardModal.vue#completeSelect`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/campaign/campaign.py`

### Other provider impact
- not discovered

### Migration/alias signal
- Legacy provider exists; no backend counterpart was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `same-app-flow` | [[apis/API - PUT campaign-item reward|PUT /campaign-item/reward]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
