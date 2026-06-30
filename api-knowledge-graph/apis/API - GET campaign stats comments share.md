# [API] GET /campaign/stats/comments/share

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Campaign Stats Comments Share |
| Method | `GET` |
| Path | `/campaign/stats/comments/share` |
| Current state | `active-backend` |
| Used by | `tagby-frontend` |
| Provided by | `tagby-backend` |
| Provider status | `backend-only` |
| Migration status | `migrated` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `unknown_entrypoint` |
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/campaign|domain: campaign]]
- [[repos/tagby-backend|tagby-backend]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/campaign|domain: campaign]] | Endpoint first path segment |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `GET fastApi.fetchComments`
- API client file: `tagby-frontend/apps/tagby/src/components/Hooks/queries/campaign-stats/comments.ts`
- Repository method(s): `fetchComments`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Hooks/queries/campaign-stats/comments.ts#fetchComments`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Hooks/queries/campaign-stats/comments.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `GET /campaign/stats/comments/share`
  - Handler: `get_posting_comment_list_share`
  - Source: `tagby-backend/application/api/src/endpoint/campaign/stats.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-backend`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/components/Hooks/queries/campaign-stats/comments.ts`

### App logic impact
- `tagby-frontend/apps/tagby/src/components/Hooks/queries/campaign-stats/comments.ts#fetchComments`

### Backend impact
- `tagby-backend/application/api/src/endpoint/campaign/stats.py`

### Legacy impact
- not discovered

### Other provider impact
- not discovered

### Migration/alias signal
- Backend provider exists; no exact legacy provider was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `same-app-flow` | [[apis/API - GET campaign stats comments biz|GET /campaign/stats/comments/biz]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
