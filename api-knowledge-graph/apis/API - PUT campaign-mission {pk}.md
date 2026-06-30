# [API] PUT /campaign-mission/{pk}

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Campaign Mission {Pk} |
| Method | `PUT` |
| Path | `/campaign-mission/{pk}` |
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
- [[domains/campaign-mission|domain: campaign-mission]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/campaign-mission|domain: campaign-mission]] | Endpoint first path segment |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `PUT axios.fetchDeleteMissions`
- API client file: `tagby-frontend/apps/tagby/src/api/campaign/create/index.ts`
- Repository method(s): `fetchDeleteMissions`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/api/campaign/create/index.ts#fetchDeleteMissions`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/api/campaign/create/index.ts`
- Usage status: `used`

### tagby-frontend
- API client: `PUT axios.putMissionData`
- API client file: `tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/Question/BasicInfo.vue`
- Repository method(s): `putMissionData`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/Question/BasicInfo.vue#putMissionData`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/Question/BasicInfo.vue`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `PUT /campaign-mission/{pk}`
  - Handler: `CampaignMissionViewSet.update`
  - Source: `tagby-api-2.0/tagby_api/views/campaign/campaign.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/api/campaign/create/index.ts`
- `tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/Question/BasicInfo.vue`

### App logic impact
- `tagby-frontend/apps/tagby/src/api/campaign/create/index.ts#fetchDeleteMissions`
- `tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/Question/BasicInfo.vue#putMissionData`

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
