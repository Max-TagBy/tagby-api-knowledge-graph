# [API] DELETE /campaign-guide/{pk}/delete

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Campaign Guide {Pk} Delete |
| Method | `DELETE` |
| Path | `/campaign-guide/{pk}/delete` |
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
- [[domains/campaign-guide|domain: campaign-guide]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/campaign-guide|domain: campaign-guide]] | Endpoint first path segment |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `DELETE axios.handleDelete`
- API client file: `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Components/Guide/CommonGuideUpload.vue`
- Repository method(s): `handleDelete`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Components/Guide/CommonGuideUpload.vue#handleDelete`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Components/Guide/CommonGuideUpload.vue`
- Usage status: `used`

### tagby-frontend
- API client: `DELETE axios.handleDelete`
- API client file: `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Components/Guide/CommonPostingUpload.vue`
- Repository method(s): `handleDelete`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Components/Guide/CommonPostingUpload.vue#handleDelete`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Components/Guide/CommonPostingUpload.vue`
- Usage status: `used`

### tagby-frontend
- API client: `DELETE axios.handleDelete`
- API client file: `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Components/Guide/InfoTable.vue`
- Repository method(s): `handleDelete`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Components/Guide/InfoTable.vue#handleDelete`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Components/Guide/InfoTable.vue`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `DELETE /campaign-guide/{pk}/delete`
  - Handler: `CampaignGuideInfoViewSet.delete_guide`
  - Source: `tagby-api-2.0/tagby_api/views/campaign/campaign_manage.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Components/Guide/CommonGuideUpload.vue`
- `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Components/Guide/CommonPostingUpload.vue`
- `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Components/Guide/InfoTable.vue`

### App logic impact
- `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Components/Guide/CommonGuideUpload.vue#handleDelete`
- `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Components/Guide/CommonPostingUpload.vue#handleDelete`
- `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Components/Guide/InfoTable.vue#handleDelete`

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
| Relation | API | Why |
| --- | --- | --- |
| `same-app-flow` | [[apis/API - POST campaign-guide create main|POST /campaign-guide/create/main]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
