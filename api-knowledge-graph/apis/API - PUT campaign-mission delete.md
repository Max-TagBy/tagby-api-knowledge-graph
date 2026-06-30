# [API] PUT /campaign-mission/delete

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Campaign Mission Delete |
| Method | `PUT` |
| Path | `/campaign-mission/delete` |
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
- API client: `PUT axios.deleteMissions`
- API client file: `tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/Question/BasicItems/RegisteredItems.vue`
- Repository method(s): `deleteMissions`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/Question/BasicItems/RegisteredItems.vue#deleteMissions`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/Question/BasicItems/RegisteredItems.vue`
- Usage status: `used`

### tagby-frontend
- API client: `PUT axios.deleteMissions`
- API client file: `tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/SimpleRecruit/Question/BasicItems/RegisteredItems.vue`
- Repository method(s): `deleteMissions`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/SimpleRecruit/Question/BasicItems/RegisteredItems.vue#deleteMissions`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/SimpleRecruit/Question/BasicItems/RegisteredItems.vue`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `PUT /campaign-mission/delete`
  - Handler: `CampaignMissionViewSet.delete_mission`
  - Source: `tagby-api-2.0/tagby_api/views/campaign/campaign.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/Question/BasicItems/RegisteredItems.vue`
- `tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/SimpleRecruit/Question/BasicItems/RegisteredItems.vue`

### App logic impact
- `tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/Question/BasicItems/RegisteredItems.vue#deleteMissions`
- `tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/SimpleRecruit/Question/BasicItems/RegisteredItems.vue#deleteMissions`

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
