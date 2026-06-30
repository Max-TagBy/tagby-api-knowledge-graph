# [API] POST /influencer/sns/remove

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Influencer Sns Remove |
| Method | `POST` |
| Path | `/influencer/sns/remove` |
| Current state | `active-mixed` |
| Used by | `tagby-app-2.0` |
| Provided by | `tagby-api-2.0, tagby-backend` |
| Provider status | `both` |
| Migration status | `mapped` |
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
- [[repos/tagby-backend|tagby-backend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/influencer|domain: influencer]] | Endpoint first path segment |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-app-2.0|tagby-app-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-app-2.0
- API client: `POST SnsApi.postSnsRemove`
- API client file: `tagby-app-2.0/lib/data/network/api/sns_api.dart`
- Repository method(s): `postSnsRemove`
- Repository caller(s):
  - `tagby-app-2.0/lib/data/repository/remote/impl/sns_repository.dart#postSnsRemove`
- Business logic caller(s):
  - `tagby-app-2.0/lib/features/main_tab/my_page/channel/social_channel_detail_bloc.dart`
- Screen/UI candidate(s):
  - `tagby-app-2.0/lib/features/main_tab/my_page/channel/social_channel_detail_screen.dart#SocialChannelDetailScreen [route-audit: app_live_entrypoint]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `POST /influencer/sns/remove`
  - Handler: `remove_influencer_sns`
  - Source: `tagby-backend/application/api/src/endpoint/user/influencer/sns.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- Route: `POST /influencer/sns/remove`
  - Handler: `InfluencerInfoViewSet.influencer_sns_remove`
  - Source: `tagby-api-2.0/tagby_api/views/influencer.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-mixed`
- Cleanup candidate: `none`

### App screen impact
- `tagby-app-2.0/lib/features/main_tab/my_page/channel/social_channel_detail_screen.dart#SocialChannelDetailScreen [route-audit: app_live_entrypoint]`

### App logic impact
- `tagby-app-2.0/lib/data/repository/remote/impl/sns_repository.dart#postSnsRemove`
- `tagby-app-2.0/lib/features/main_tab/my_page/channel/social_channel_detail_bloc.dart`

### Backend impact
- `tagby-backend/application/api/src/endpoint/user/influencer/sns.py`

### Legacy impact
- `tagby-api-2.0/tagby_api/views/influencer.py`

### Other provider impact
- not discovered

### Migration/alias signal
- Same normalized path exists in both `tagby-api-2.0` and `tagby-backend`; check response compatibility before cleanup.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
