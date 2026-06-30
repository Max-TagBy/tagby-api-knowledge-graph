# [API] POST /action/

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Action |
| Method | `POST` |
| Path | `/action/` |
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
- [[domains/action|domain: action]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]
- [[repos/tagby-app-2.0|tagby-app-2.0]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/action|domain: action]] | Endpoint first path segment |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-app-2.0|tagby-app-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-app-2.0
- API client: `POST CommonApi.postActionLog`
- API client file: `tagby-app-2.0/lib/data/network/api/common_api.dart`
- Repository method(s): `postActionLog`
- Repository caller(s):
  - `tagby-app-2.0/lib/data/repository/remote/impl/common_repository.dart#postActionLog`
- Business logic caller(s):
  - `tagby-app-2.0/lib/features/main_tab/my_page/widgets/components/legacy_add_new_social_channel.dart`
  - `tagby-app-2.0/lib/features/main_tab/my_page/widgets/components/legacy_social_channel_card_square.dart`
- Screen/UI candidate(s):
  - `tagby-app-2.0/lib/features/main_tab/my_page/widgets/components/legacy_add_new_social_channel.dart#LegacyNaverModalSheet [route-audit: app_live_entrypoint]`
- Usage status: `used`

### tagby-frontend
- API client: `POST tagbyAPI.tagbyAPI`
- API client file: `tagby-frontend/apps/link/apis/log/index.ts`
- Repository method(s): `not discovered`
- Repository caller(s):
  - `tagby-frontend/apps/link/apis/log/index.ts`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/link/apis/log/index.ts`
- Usage status: `used`

### tagby-frontend
- API client: `POST syncAPI.post`
- API client file: `tagby-frontend/apps/tagby/src/api/log/index.ts`
- Repository method(s): `not discovered`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/api/log/index.ts`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/api/log/index.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `ANY /action/`
  - Handler: `set_action_log`
  - Source: `tagby-api-2.0/tagby_api/config/urls.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-app-2.0/lib/features/main_tab/my_page/widgets/components/legacy_add_new_social_channel.dart#LegacyNaverModalSheet [route-audit: app_live_entrypoint]`
- `tagby-frontend/apps/link/apis/log/index.ts`
- `tagby-frontend/apps/tagby/src/api/log/index.ts`

### App logic impact
- `tagby-app-2.0/lib/data/repository/remote/impl/common_repository.dart#postActionLog`
- `tagby-app-2.0/lib/features/main_tab/my_page/widgets/components/legacy_add_new_social_channel.dart`
- `tagby-app-2.0/lib/features/main_tab/my_page/widgets/components/legacy_social_channel_card_square.dart`
- `tagby-frontend/apps/link/apis/log/index.ts`
- `tagby-frontend/apps/tagby/src/api/log/index.ts`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/config/urls.py`

### Other provider impact
- not discovered

### Migration/alias signal
- Legacy provider exists; no backend counterpart was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
