# [API] GET /biz/bookmark/sns

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Biz Bookmark Sns |
| Method | `GET` |
| Path | `/biz/bookmark/sns` |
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
- [[domains/biz|domain: biz]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]
- [[repos/tagby-async-2.0|tagby-async-2.0]]
- [[repos/tagby-backend|tagby-backend]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/biz|domain: biz]] | Endpoint first path segment |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-async-2.0|tagby-async-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `GET syncAPI.fetchSavedInfInfo`
- API client file: `tagby-frontend/apps/tagby/src/api/influencer/manage.ts`
- Repository method(s): `fetchSavedInfInfo`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/api/influencer/manage.ts#fetchSavedInfInfo`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/api/influencer/manage.ts`
- Usage status: `used`

### tagby-frontend
- API client: `PUT syncAPI.fetchSavedInfInfo`
- API client file: `tagby-frontend/apps/tagby/src/api/influencer/manage.ts`
- Repository method(s): `fetchSavedInfInfo`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/api/influencer/manage.ts#fetchSavedInfInfo`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/api/influencer/manage.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `GET /biz/bookmark/sns`
  - Handler: `get_bookmark_sns_info`
  - Source: `tagby-backend/application/api/src/endpoint/advertiser/bookmark.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- Route: `ANY /biz/bookmark/sns/`
  - Handler: `adv_bookmark_sns`
  - Source: `tagby-api-2.0/tagby_api/config/urls.py`
  - Confidence: `confirmed`

### tagby-async-2.0
- Route: `GET /biz/bookmark/sns`
  - Handler: `get_bookmark_sns_info`
  - Source: `tagby-async-2.0/src/endpoint/advertiser/bookmark.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-provider`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/api/influencer/manage.ts`

### App logic impact
- `tagby-frontend/apps/tagby/src/api/influencer/manage.ts#fetchSavedInfInfo`

### Backend impact
- `tagby-backend/application/api/src/endpoint/advertiser/bookmark.py`

### Legacy impact
- `tagby-api-2.0/tagby_api/config/urls.py`

### Other provider impact
- `tagby-async-2.0/src/endpoint/advertiser/bookmark.py`

### Migration/alias signal
- Same normalized path exists in both `tagby-api-2.0` and `tagby-backend`; check response compatibility before cleanup.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
