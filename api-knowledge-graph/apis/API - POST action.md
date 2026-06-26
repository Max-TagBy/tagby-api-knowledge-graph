---
type: api
method: "POST"
path: "/action/"
state: "active-legacy"
domain: "action"
provider_status: "legacy-only"
migration_status: "not-started"
cleanup_status: "not-a-cleanup-candidate"
usage_status: "used"
confidence: "confirmed"
repos:
  - "tagby-app-2.0"
  - "tagby-api-2.0"
providers:
  - "tagby-api-2.0"
used_by:
  - "tagby-app-2.0"
tags:
  - "api"
  - "state/active-legacy"
  - "domain/action"
  - "repo/tagby-app-2-0"
  - "repo/tagby-api-2-0"
generated_by: "api_graph_harness"
generated_at: "2026-06-26T02:53:36Z"
---
# [API] POST /action/

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Action |
| Method | `POST` |
| Path | `/action/` |
| Current state | `active-legacy` |
| Used by | `tagby-app-2.0` |
| Provided by | `tagby-api-2.0` |
| Provider status | `legacy-only` |
| Migration status | `not-started` |
| Cleanup status | `not-a-cleanup-candidate` |
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/action|domain: action]]
- [[repos/tagby-app-2.0|tagby-app-2.0]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/action|domain: action]] | Endpoint first path segment |
| `repo` | [[repos/tagby-app-2.0|tagby-app-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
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
  - `tagby-app-2.0/lib/features/main_tab/my_page/widgets/components/legacy_add_new_social_channel.dart#LegacyNaverModalSheet [route-audit: actual]`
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
- `tagby-app-2.0/lib/features/main_tab/my_page/widgets/components/legacy_add_new_social_channel.dart#LegacyNaverModalSheet [route-audit: actual]`

### App logic impact
- `tagby-app-2.0/lib/data/repository/remote/impl/common_repository.dart#postActionLog`
- `tagby-app-2.0/lib/features/main_tab/my_page/widgets/components/legacy_add_new_social_channel.dart`
- `tagby-app-2.0/lib/features/main_tab/my_page/widgets/components/legacy_social_channel_card_square.dart`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/config/urls.py`

### Migration/alias signal
- Legacy provider exists; no backend counterpart was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->

## Side Effect Watch
<!-- AUTO:SIDE_EFFECT_WATCH_START -->
- [ ] Response field or type changed?
- [ ] App DTO/model parsing affected?
- [ ] Empty/error/loading state affected?
- [ ] Screen-specific behavior affected?
- [ ] Same behavior exists in both `tagby-api-2.0` and `tagby-backend`?
- [ ] Alias or renamed endpoint needs confirmation?
- Provider status: `legacy-only`
- Confidence: `confirmed`
<!-- AUTO:SIDE_EFFECT_WATCH_END -->

## Human Notes
- Purpose: TODO
- Policy: TODO
- Migration decision: TODO
- Delete decision: TODO
- History: created by api_graph_harness at 2026-06-25T08:53:35Z
