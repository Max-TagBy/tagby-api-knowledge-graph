# [API] POST /campaign/info/public

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Campaign Info Public |
| Method | `POST` |
| Path | `/campaign/info/public` |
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
- API client: `POST tagbyAPI.post`
- API client file: `tagby-frontend/apps/intoss/src/api/campaign/detail.ts`
- Repository method(s): `not discovered`
- Repository caller(s):
  - `tagby-frontend/apps/intoss/src/api/campaign/detail.ts`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/intoss/src/api/campaign/detail.ts`
- Usage status: `used`

### tagby-frontend
- API client: `POST tagbyAPI.tagbyAPI`
- API client file: `tagby-frontend/apps/main/api/recruit/index.ts`
- Repository method(s): `not discovered`
- Repository caller(s):
  - `tagby-frontend/apps/main/api/recruit/index.ts`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/main/api/recruit/index.ts`
- Usage status: `used`

### tagby-frontend
- API client: `POST axios.getCampaignInfo`
- API client file: `tagby-frontend/apps/tagby/src/components/FileBox/Hooks/useFileBoxCampaign.ts`
- Repository method(s): `getCampaignInfo`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/FileBox/Hooks/useFileBoxCampaign.ts#getCampaignInfo`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/FileBox/Hooks/useFileBoxCampaign.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `POST /campaign/info/public`
  - Handler: `CampaignViewSet.get_campaign_info_for_share`
  - Source: `tagby-api-2.0/tagby_api/views/campaign/campaign.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/intoss/src/api/campaign/detail.ts`
- `tagby-frontend/apps/main/api/recruit/index.ts`
- `tagby-frontend/apps/tagby/src/components/FileBox/Hooks/useFileBoxCampaign.ts`

### App logic impact
- `tagby-frontend/apps/intoss/src/api/campaign/detail.ts`
- `tagby-frontend/apps/main/api/recruit/index.ts`
- `tagby-frontend/apps/tagby/src/components/FileBox/Hooks/useFileBoxCampaign.ts#getCampaignInfo`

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
| `same-app-flow` | [[apis/API - GET campaign {pk}|GET /campaign/{pk}]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
