# [API] GET /interest/inf

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Interest Inf |
| Method | `GET` |
| Path | `/interest/inf` |
| Current state | `active-backend` |
| Used by | `tagby-app-2.0` |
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
- [[domains/interest|domain: interest]]
- [[repos/tagby-app-2.0|tagby-app-2.0]]
- [[repos/tagby-backend|tagby-backend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/interest|domain: interest]] | Endpoint first path segment |
| `repo` | [[repos/tagby-app-2.0|tagby-app-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-app-2.0
- API client: `GET SignUpAsyncApi.getInterestData`
- API client file: `tagby-app-2.0/lib/data/network/api/sign_up_async_api.dart`
- Repository method(s): `getInterestData`
- Repository caller(s):
  - `tagby-app-2.0/lib/data/repository/remote/impl/sign_up_repository.dart#getInterestData`
- Business logic caller(s):
  - `tagby-app-2.0/lib/features/launch/sign_up/screen/interest_setup_screen.dart`
  - `tagby-app-2.0/lib/features/launch/sign_up/screen/region_setup_screen.dart`
  - `tagby-app-2.0/lib/features/main_tab/my_page/interest_settings/interest_settings_screen.dart`
  - `tagby-app-2.0/lib/features/main_tab/my_page/interest_settings/region_settings_screen.dart`
- Screen/UI candidate(s):
  - `tagby-app-2.0/lib/features/launch/sign_up/screen/interest_setup_screen.dart#InterestSetupScreen [route-audit: app_live_entrypoint]`
  - `tagby-app-2.0/lib/features/launch/sign_up/screen/region_setup_screen.dart#RegionSetupScreen [route-audit: app_live_entrypoint]`
  - `tagby-app-2.0/lib/features/main_tab/my_page/interest_settings/interest_settings_screen.dart#InterestSettingsScreen [route-audit: app_live_entrypoint]`
  - `tagby-app-2.0/lib/features/main_tab/my_page/interest_settings/region_settings_screen.dart#RegionSettingsScreen [route-audit: app_live_entrypoint]`
- Usage status: `used`

### tagby-app-2.0
- API client: `PUT SignUpAsyncApi.updateInterest`
- API client file: `tagby-app-2.0/lib/data/network/api/sign_up_async_api.dart`
- Repository method(s): `updateInterest`
- Repository caller(s):
  - `tagby-app-2.0/lib/data/repository/remote/impl/sign_up_repository.dart#updateInterest`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - not discovered
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `GET /interest/inf`
  - Handler: `get_influencer_interests`
  - Source: `tagby-backend/application/api/src/endpoint/interest.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-backend`
- Cleanup candidate: `none`

### App screen impact
- `tagby-app-2.0/lib/features/launch/sign_up/screen/interest_setup_screen.dart#InterestSetupScreen [route-audit: app_live_entrypoint]`
- `tagby-app-2.0/lib/features/launch/sign_up/screen/region_setup_screen.dart#RegionSetupScreen [route-audit: app_live_entrypoint]`
- `tagby-app-2.0/lib/features/main_tab/my_page/interest_settings/interest_settings_screen.dart#InterestSettingsScreen [route-audit: app_live_entrypoint]`
- `tagby-app-2.0/lib/features/main_tab/my_page/interest_settings/region_settings_screen.dart#RegionSettingsScreen [route-audit: app_live_entrypoint]`

### App logic impact
- `tagby-app-2.0/lib/data/repository/remote/impl/sign_up_repository.dart#getInterestData`
- `tagby-app-2.0/lib/data/repository/remote/impl/sign_up_repository.dart#updateInterest`
- `tagby-app-2.0/lib/features/launch/sign_up/screen/interest_setup_screen.dart`
- `tagby-app-2.0/lib/features/launch/sign_up/screen/region_setup_screen.dart`
- `tagby-app-2.0/lib/features/main_tab/my_page/interest_settings/interest_settings_screen.dart`
- `tagby-app-2.0/lib/features/main_tab/my_page/interest_settings/region_settings_screen.dart`

### Backend impact
- `tagby-backend/application/api/src/endpoint/interest.py`

### Legacy impact
- not discovered

### Other provider impact
- not discovered

### Migration/alias signal
- Backend provider exists; no exact legacy provider was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
