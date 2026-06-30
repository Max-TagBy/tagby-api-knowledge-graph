# [API] POST /pre-posting/submit

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Pre Posting Submit |
| Method | `POST` |
| Path | `/pre-posting/submit` |
| Current state | `active-legacy` |
| Used by | `tagby-app-2.0, tagby-frontend` |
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
- [[domains/pre-posting|domain: pre-posting]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]
- [[repos/tagby-app-2.0|tagby-app-2.0]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/pre-posting|domain: pre-posting]] | Endpoint first path segment |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-app-2.0|tagby-app-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-app-2.0
- API client: `POST CampaignMissionManagementAsyncApi.postAddPrePostingYoutube`
- API client file: `tagby-app-2.0/lib/data/network/api/campaign_mission_management_api.dart`
- Repository method(s): `postAddPrePostingYoutube`
- Repository caller(s):
  - `tagby-app-2.0/lib/data/repository/remote/impl/campaign_repository.dart#postAddPrePostingYoutube`
- Business logic caller(s):
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/submit/youtube_temp_link_submit_screen.dart`
- Screen/UI candidate(s):
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/submit/youtube_temp_link_submit_screen.dart#YoutubeTempLinkSubmitScreen [route-audit: app_live_entrypoint]`
- Usage status: `used`

### tagby-frontend
- API client: `POST axios.getFiles`
- API client file: `tagby-frontend/apps/tagby/src/api/file-box/index.ts`
- Repository method(s): `getFiles`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/api/file-box/index.ts#getFiles`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/api/file-box/index.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `POST /pre-posting/submit`
  - Handler: `PrePostingInfoViewSet.new_create_pre_posting`
  - Source: `tagby-api-2.0/tagby_api/views/campaign/campaign_manage.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/submit/youtube_temp_link_submit_screen.dart#YoutubeTempLinkSubmitScreen [route-audit: app_live_entrypoint]`
- `tagby-frontend/apps/tagby/src/api/file-box/index.ts`

### App logic impact
- `tagby-app-2.0/lib/data/repository/remote/impl/campaign_repository.dart#postAddPrePostingYoutube`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/submit/youtube_temp_link_submit_screen.dart`
- `tagby-frontend/apps/tagby/src/api/file-box/index.ts#getFiles`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/campaign/campaign_manage.py`

### Other provider impact
- not discovered

### Migration/alias signal
- App flow appears migrated or aliased: `PUT /filebox/multi-delete/inf`.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `migration-counterpart` | [[apis/API - PUT filebox multi-delete inf|PUT /filebox/multi-delete/inf]] | `migrated-via-app-wrapper` from static migration scan |
| `same-app-flow` | [[apis/API - GET file list INF {}|GET /file/list/INF/{}/]] | Same app repository method |
| `same-app-flow` | [[apis/API - PUT filebox multi-delete inf|PUT /filebox/multi-delete/inf]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
