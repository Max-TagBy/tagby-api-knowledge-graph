# [API] POST /influencer/filebox/code/issue

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Influencer Filebox Code Issue |
| Method | `POST` |
| Path | `/influencer/filebox/code/issue` |
| Current state | `active-legacy` |
| Used by | `tagby-app-2.0` |
| Provided by | `tagby-api-2.0` |
| Provider status | `legacy-only` |
| Migration status | `not-started` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `live_or_referenced` |
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/influencer|domain: influencer]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]
- [[repos/tagby-app-2.0|tagby-app-2.0]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/influencer|domain: influencer]] | Endpoint first path segment |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-app-2.0|tagby-app-2.0]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-app-2.0
- API client: `POST FileBoxApi.postFileBoxCode`
- API client file: `tagby-app-2.0/lib/data/network/api/filebox_api.dart`
- Repository method(s): `postFileBoxCode`
- Repository caller(s):
  - `tagby-app-2.0/lib/data/repository/remote/impl/file_box_repository.dart#postFileBoxCode`
- Business logic caller(s):
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/submit/file_box_code_bloc.dart`
- Screen/UI candidate(s):
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/submit/file_box_code_naver_blog_screen.dart#FileBoxCodeNaverBlogScreen [route-audit: app_live_entrypoint]`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/submit/file_box_code_screen.dart#FileBoxCodeScreen [route-audit: app_live_entrypoint]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `POST /influencer/filebox/code/issue`
  - Handler: `InfluencerInfoViewSet.filebox_code_issue`
  - Source: `tagby-api-2.0/tagby_api/views/influencer.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/submit/file_box_code_naver_blog_screen.dart#FileBoxCodeNaverBlogScreen [route-audit: app_live_entrypoint]`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/submit/file_box_code_screen.dart#FileBoxCodeScreen [route-audit: app_live_entrypoint]`

### App logic impact
- `tagby-app-2.0/lib/data/repository/remote/impl/file_box_repository.dart#postFileBoxCode`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/participation/mission/pre_post/submit/file_box_code_bloc.dart`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/influencer.py`

### Other provider impact
- not discovered

### Migration/alias signal
- Legacy provider exists; no backend counterpart was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
