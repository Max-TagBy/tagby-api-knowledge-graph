# [API] POST /recommend/graph/find-similar-tags

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Recommend Graph Find Similar Tags |
| Method | `POST` |
| Path | `/recommend/graph/find-similar-tags` |
| Current state | `active-provider` |
| Used by | `tagby-admin-front` |
| Provided by | `tagby-async-2.0, tagby-backend` |
| Provider status | `multi-provider` |
| Migration status | `mapped` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `live_or_referenced` |
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/recommend|domain: recommend]]
- [[repos/tagby-admin-front|tagby-admin-front]]
- [[repos/tagby-async-2.0|tagby-async-2.0]]
- [[repos/tagby-backend|tagby-backend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/recommend|domain: recommend]] | Endpoint first path segment |
| `repo` | [[repos/tagby-admin-front|tagby-admin-front]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-async-2.0|tagby-async-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-admin-front
- API client: `POST axiosFrame.queryRelatedTags`
- API client file: `tagby-admin-front/src/views/member/inf-recommend/detail/api.js`
- Repository method(s): `queryRelatedTags`
- Repository caller(s):
  - `tagby-admin-front/src/views/member/inf-recommend/detail/api.js#queryRelatedTags`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/member/inf-recommend/detail/api.js [route-audit: live_depth via member-inf-recommend-create]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `POST /recommend/graph/find-similar-tags`
  - Handler: `find_similar_tags`
  - Source: `tagby-backend/application/api/src/endpoint/recommend/graph.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered

### tagby-async-2.0
- Route: `POST /recommend/graph/find-similar-tags`
  - Handler: `find_similar_tags`
  - Source: `tagby-async-2.0/src/endpoint/recommend/graph.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-provider`
- Cleanup candidate: `none`

### App screen impact
- `tagby-admin-front/src/views/member/inf-recommend/detail/api.js [route-audit: live_depth via member-inf-recommend-create]`

### App logic impact
- `tagby-admin-front/src/views/member/inf-recommend/detail/api.js#queryRelatedTags`

### Backend impact
- `tagby-backend/application/api/src/endpoint/recommend/graph.py`

### Legacy impact
- not discovered

### Other provider impact
- `tagby-async-2.0/src/endpoint/recommend/graph.py`

### Migration/alias signal
- Backend provider exists; no exact legacy provider was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
