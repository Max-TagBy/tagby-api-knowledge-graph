# [API] GET /app-intro-widget/dashboard

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | App Intro Widget Dashboard |
| Method | `GET` |
| Path | `/app-intro-widget/dashboard` |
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
- [[domains/app-intro-widget|domain: app-intro-widget]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]
- [[repos/tagby-app-2.0|tagby-app-2.0]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/app-intro-widget|domain: app-intro-widget]] | Endpoint first path segment |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-app-2.0|tagby-app-2.0]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-app-2.0
- API client: `GET CommonApi.getOnboardingWidgets`
- API client file: `tagby-app-2.0/lib/data/network/api/common_api.dart`
- Repository method(s): `getOnboardingWidgets`
- Repository caller(s):
  - `tagby-app-2.0/lib/data/repository/remote/impl/common_repository.dart#getOnboardingWidgets`
- Business logic caller(s):
  - `tagby-app-2.0/lib/features/launch/new_launch_bloc.dart`
- Screen/UI candidate(s):
  - `tagby-app-2.0/lib/features/launch/new_launch_screen.dart#NewLaunchScreen [route-audit: app_live_entrypoint]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `GET /app-intro-widget/dashboard`
  - Handler: `AppIntroWidgetViewSet.get_dashboard`
  - Source: `tagby-api-2.0/tagby_api/views/app_widget/intro.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-app-2.0/lib/features/launch/new_launch_screen.dart#NewLaunchScreen [route-audit: app_live_entrypoint]`

### App logic impact
- `tagby-app-2.0/lib/data/repository/remote/impl/common_repository.dart#getOnboardingWidgets`
- `tagby-app-2.0/lib/features/launch/new_launch_bloc.dart`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/app_widget/intro.py`

### Other provider impact
- not discovered

### Migration/alias signal
- Legacy provider exists; no backend counterpart was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
