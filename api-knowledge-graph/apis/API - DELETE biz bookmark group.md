# [API] DELETE /biz/bookmark/group

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Biz Bookmark Group |
| Method | `DELETE` |
| Path | `/biz/bookmark/group` |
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
- API client: `DELETE syncAPI.fetchDeleteInfGroup`
- API client file: `tagby-frontend/apps/tagby/src/api/influencer/manage.ts`
- Repository method(s): `fetchDeleteInfGroup`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/api/influencer/manage.ts#fetchDeleteInfGroup`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/api/influencer/manage.ts`
- Usage status: `used`

### tagby-frontend
- API client: `POST syncAPI.fetchCreateInfGroup`
- API client file: `tagby-frontend/apps/tagby/src/api/influencer/manage.ts`
- Repository method(s): `fetchCreateInfGroup`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/api/influencer/manage.ts#fetchCreateInfGroup`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/api/influencer/manage.ts`
- Usage status: `used`

### tagby-frontend
- API client: `PUT syncAPI.fetchCreateInfGroup`
- API client file: `tagby-frontend/apps/tagby/src/api/influencer/manage.ts`
- Repository method(s): `fetchCreateInfGroup`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/api/influencer/manage.ts#fetchCreateInfGroup`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/api/influencer/manage.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `DELETE /biz/bookmark/group`
  - Handler: `delete_bookmark_group`
  - Source: `tagby-backend/application/api/src/endpoint/advertiser/bookmark.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- Route: `ANY /biz/bookmark/group/`
  - Handler: `adv_bookmark_group`
  - Source: `tagby-api-2.0/tagby_api/config/urls.py`
  - Confidence: `confirmed`

### tagby-async-2.0
- Route: `DELETE /biz/bookmark/group`
  - Handler: `delete_bookmark_group`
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
- `tagby-frontend/apps/tagby/src/api/influencer/manage.ts#fetchCreateInfGroup`
- `tagby-frontend/apps/tagby/src/api/influencer/manage.ts#fetchDeleteInfGroup`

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
| Relation | API | Why |
| --- | --- | --- |
| `same-app-flow` | [[apis/API - GET biz bookmark group-detail|GET /biz/bookmark/group-detail]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
