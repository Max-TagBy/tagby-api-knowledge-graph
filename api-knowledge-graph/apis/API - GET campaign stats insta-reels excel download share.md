# [API] GET /campaign/stats/insta-reels/excel/download/share

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Campaign Stats Insta Reels Excel Download Share |
| Method | `GET` |
| Path | `/campaign/stats/insta-reels/excel/download/share` |
| Current state | `active-provider` |
| Used by | `tagby-frontend` |
| Provided by | `tagby-async-2.0, tagby-backend` |
| Provider status | `multi-provider` |
| Migration status | `mapped` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `unknown_entrypoint` |
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/campaign|domain: campaign]]
- [[repos/tagby-async-2.0|tagby-async-2.0]]
- [[repos/tagby-backend|tagby-backend]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/campaign|domain: campaign]] | Endpoint first path segment |
| `repo` | [[repos/tagby-async-2.0|tagby-async-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `GET fastApi.get`
- API client file: `tagby-frontend/apps/tagby/src/components/Hooks/queries/campaign-stats/excel.ts`
- Repository method(s): `not discovered`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Hooks/queries/campaign-stats/excel.ts`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Hooks/queries/campaign-stats/excel.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `GET /campaign/stats/insta-reels/excel/download/share`
  - Handler: `get_insta_reels_camp_excel_download_share`
  - Source: `tagby-backend/application/api/src/endpoint/campaign/stats.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered

### tagby-async-2.0
- Route: `GET /campaign/stats/insta-reels/excel/download/share`
  - Handler: `get_insta_reels_camp_excel_download_share`
  - Source: `tagby-async-2.0/src/endpoint/campaign/stats.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-provider`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/components/Hooks/queries/campaign-stats/excel.ts`

### App logic impact
- `tagby-frontend/apps/tagby/src/components/Hooks/queries/campaign-stats/excel.ts`

### Backend impact
- `tagby-backend/application/api/src/endpoint/campaign/stats.py`

### Legacy impact
- not discovered

### Other provider impact
- `tagby-async-2.0/src/endpoint/campaign/stats.py`

### Migration/alias signal
- Backend provider exists; no exact legacy provider was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
