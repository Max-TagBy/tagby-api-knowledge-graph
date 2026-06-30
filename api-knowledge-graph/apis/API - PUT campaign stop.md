# [API] PUT /campaign/stop

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Campaign Stop |
| Method | `PUT` |
| Path | `/campaign/stop` |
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
- [[domains/campaign|domain: campaign]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/campaign|domain: campaign]] | Endpoint first path segment |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `PUT axios.endCampaign`
- API client file: `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Compt/Sidebar.vue`
- Repository method(s): `endCampaign`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Compt/Sidebar.vue#endCampaign`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Compt/Sidebar.vue`
- Usage status: `used`

### tagby-frontend
- API client: `PUT axios.endCampaign`
- API client file: `tagby-frontend/apps/tagby/src/components/Campaign/Manage/PurchaseReview/Sidebar.vue`
- Repository method(s): `endCampaign`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Manage/PurchaseReview/Sidebar.vue#endCampaign`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Manage/PurchaseReview/Sidebar.vue`
- Usage status: `used`

### tagby-frontend
- API client: `PUT axios.endCampaign`
- API client file: `tagby-frontend/apps/tagby/src/components/Campaign/Manage/SimpleRecruit/Sidebar.vue`
- Repository method(s): `endCampaign`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Manage/SimpleRecruit/Sidebar.vue#endCampaign`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Manage/SimpleRecruit/Sidebar.vue`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `PUT /campaign/stop`
  - Handler: `CampaignViewSet.campaign_change_progressed`
  - Source: `tagby-api-2.0/tagby_api/views/campaign/campaign.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Compt/Sidebar.vue`
- `tagby-frontend/apps/tagby/src/components/Campaign/Manage/PurchaseReview/Sidebar.vue`
- `tagby-frontend/apps/tagby/src/components/Campaign/Manage/SimpleRecruit/Sidebar.vue`

### App logic impact
- `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Compt/Sidebar.vue#endCampaign`
- `tagby-frontend/apps/tagby/src/components/Campaign/Manage/PurchaseReview/Sidebar.vue#endCampaign`
- `tagby-frontend/apps/tagby/src/components/Campaign/Manage/SimpleRecruit/Sidebar.vue#endCampaign`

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
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
