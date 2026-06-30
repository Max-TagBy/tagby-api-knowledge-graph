# [API] GET /campaign/{pk}

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Campaign {Pk} |
| Method | `GET` |
| Path | `/campaign/{pk}` |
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
- API client: `GET axios.get`
- API client file: `tagby-frontend/apps/tagby/src/api/campaign/create/index.ts`
- Repository method(s): `not discovered`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/api/campaign/create/index.ts`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/api/campaign/create/index.ts`
- Usage status: `used`

### tagby-frontend
- API client: `PUT axios.putCampaignInfo`
- API client file: `tagby-frontend/apps/tagby/src/api/campaign/create/index.ts`
- Repository method(s): `putCampaignInfo`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/api/campaign/create/index.ts#putCampaignInfo`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/api/campaign/create/index.ts`
- Usage status: `used`

### tagby-frontend
- API client: `DELETE axios.delete`
- API client file: `tagby-frontend/apps/tagby/src/api/campaign/dashboard/index.ts`
- Repository method(s): `not discovered`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/api/campaign/dashboard/index.ts`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/api/campaign/dashboard/index.ts`
- Usage status: `used`

### tagby-frontend
- API client: `PUT axios.putCampaignInfo`
- API client file: `tagby-frontend/apps/tagby/src/components/Campaign/Hooks/putCampaignInfo.ts`
- Repository method(s): `putCampaignInfo`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Hooks/putCampaignInfo.ts#putCampaignInfo`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Hooks/putCampaignInfo.ts`
- Usage status: `used`

### tagby-frontend
- API client: `GET axios.getCampaignInfo`
- API client file: `tagby-frontend/apps/tagby/src/components/Chat/Hooks/useChatList.ts`
- Repository method(s): `getCampaignInfo`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Chat/Hooks/useChatList.ts#getCampaignInfo`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Chat/Hooks/useChatList.ts`
- Usage status: `used`

### tagby-frontend
- API client: `DELETE axios.deleteCampaign`
- API client file: `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Components/Info/Info.vue`
- Repository method(s): `deleteCampaign`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Components/Info/Info.vue#deleteCampaign`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Components/Info/Info.vue`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `GET /campaign/{pk}`
  - Handler: `CampaignViewSet.retrieve`
  - Source: `tagby-api-2.0/tagby_api/views/campaign/campaign.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/api/campaign/create/index.ts`
- `tagby-frontend/apps/tagby/src/api/campaign/dashboard/index.ts`
- `tagby-frontend/apps/tagby/src/components/Campaign/Hooks/putCampaignInfo.ts`
- `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Components/Info/Info.vue`
- `tagby-frontend/apps/tagby/src/components/Chat/Hooks/useChatList.ts`

### App logic impact
- `tagby-frontend/apps/tagby/src/api/campaign/create/index.ts`
- `tagby-frontend/apps/tagby/src/api/campaign/create/index.ts#putCampaignInfo`
- `tagby-frontend/apps/tagby/src/api/campaign/dashboard/index.ts`
- `tagby-frontend/apps/tagby/src/components/Campaign/Hooks/putCampaignInfo.ts#putCampaignInfo`
- `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Components/Info/Info.vue#deleteCampaign`
- `tagby-frontend/apps/tagby/src/components/Chat/Hooks/useChatList.ts#getCampaignInfo`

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
| `same-app-flow` | [[apis/API - POST campaign-reward|POST /campaign-reward/]] | Same app repository method |
| `same-app-flow` | [[apis/API - PUT campaign update-selected-at|PUT /campaign/update-selected-at]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST campaign info public|POST /campaign/info/public]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
