# [API] GET /sns/statistics/posting-image

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Sns Statistics Posting Image |
| Method | `GET` |
| Path | `/sns/statistics/posting-image` |
| Current state | `active-provider` |
| Used by | `tagby-frontend` |
| Provided by | `tagby-api-2.0, tagby-async-2.0, tagby-backend` |
| Provider status | `multi-provider` |
| Migration status | `mapped` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `unknown_entrypoint` |
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/sns|domain: sns]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]
- [[repos/tagby-async-2.0|tagby-async-2.0]]
- [[repos/tagby-backend|tagby-backend]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/sns|domain: sns]] | Endpoint first path segment |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-async-2.0|tagby-async-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `GET fastAsyncAPI.get`
- API client file: `tagby-frontend/apps/tagby/src/api/influencer/index.ts`
- Repository method(s): `not discovered`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/api/influencer/index.ts`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/api/influencer/index.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `GET /sns/statistics/posting-image`
  - Handler: `get_statistics_posting_image`
  - Source: `tagby-backend/application/api/src/endpoint/sns/statistics.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- Route: `GET /sns/statistics/posting-image`
  - Handler: `SNSInfoViewSet.get_statistics_posting_image`
  - Source: `tagby-api-2.0/tagby_api/views/sns/sns.py`
  - Confidence: `confirmed`

### tagby-async-2.0
- Route: `GET /sns/statistics/posting-image`
  - Handler: `get_statistics_posting_image`
  - Source: `tagby-async-2.0/src/endpoint/sns/statistics.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-provider`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/api/influencer/index.ts`

### App logic impact
- `tagby-frontend/apps/tagby/src/api/influencer/index.ts`

### Backend impact
- `tagby-backend/application/api/src/endpoint/sns/statistics.py`

### Legacy impact
- `tagby-api-2.0/tagby_api/views/sns/sns.py`

### Other provider impact
- `tagby-async-2.0/src/endpoint/sns/statistics.py`

### Migration/alias signal
- Same normalized path exists in both `tagby-api-2.0` and `tagby-backend`; check response compatibility before cleanup.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
