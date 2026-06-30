# [API] POST /sns/inf

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Sns Inf |
| Method | `POST` |
| Path | `/sns/inf` |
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
- [[domains/sns|domain: sns]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]
- [[repos/tagby-app-2.0|tagby-app-2.0]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/sns|domain: sns]] | Endpoint first path segment |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-app-2.0|tagby-app-2.0]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-app-2.0
- API client: `POST SnsApi.postSnsConnect`
- API client file: `tagby-app-2.0/lib/data/network/api/sns_api.dart`
- Repository method(s): `postSnsConnect`
- Repository caller(s):
  - `tagby-app-2.0/lib/data/repository/remote/impl/sns_repository.dart#postSnsConnect`
- Business logic caller(s):
  - `tagby-app-2.0/lib/features/webview/tagby_inapp_webview.dart`
- Screen/UI candidate(s):
  - `tagby-app-2.0/lib/features/webview/tagby_inapp_webview.dart#TagbyWebViewScreen [route-audit: app_live_entrypoint]`
- Usage status: `used`

### tagby-app-2.0
- API client: `PUT SnsApi.putSnsReconnect`
- API client file: `tagby-app-2.0/lib/data/network/api/sns_api.dart`
- Repository method(s): `putSnsReconnect`
- Repository caller(s):
  - `tagby-app-2.0/lib/data/repository/remote/impl/sns_repository.dart#putSnsReconnect`
- Business logic caller(s):
  - `tagby-app-2.0/lib/features/webview/tagby_inapp_webview.dart`
- Screen/UI candidate(s):
  - `tagby-app-2.0/lib/features/webview/tagby_inapp_webview.dart#TagbyWebViewScreen [route-audit: app_live_entrypoint]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `POST,PUT /sns/inf`
  - Handler: `SNSInfoViewSet.sns_manage_inf`
  - Source: `tagby-api-2.0/tagby_api/views/sns/sns.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-app-2.0/lib/features/webview/tagby_inapp_webview.dart#TagbyWebViewScreen [route-audit: app_live_entrypoint]`

### App logic impact
- `tagby-app-2.0/lib/data/repository/remote/impl/sns_repository.dart#postSnsConnect`
- `tagby-app-2.0/lib/data/repository/remote/impl/sns_repository.dart#putSnsReconnect`
- `tagby-app-2.0/lib/features/webview/tagby_inapp_webview.dart`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/sns/sns.py`

### Other provider impact
- not discovered

### Migration/alias signal
- Legacy provider exists; no backend counterpart was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
