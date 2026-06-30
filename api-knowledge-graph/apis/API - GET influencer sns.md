# [API] GET /influencer/sns

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Influencer Sns |
| Method | `GET` |
| Path | `/influencer/sns` |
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
- API client: `GET InfluencerApi.getSns`
- API client file: `tagby-app-2.0/lib/data/network/api/influencer_api.dart`
- Repository method(s): `getSns`
- Repository caller(s):
  - `tagby-app-2.0/lib/data/repository/remote/impl/influencer_repository.dart#getSns`
- Business logic caller(s):
  - `tagby-app-2.0/lib/features/campaign/applicate/applicate_process_sns_and_delivery_screen.dart`
  - `tagby-app-2.0/lib/features/main_tab/my_page/widgets/components/legacy_add_new_social_channel.dart`
  - `tagby-app-2.0/lib/features/main_tab/my_page/widgets/components/legacy_social_channel_card_square.dart`
- Screen/UI candidate(s):
  - `tagby-app-2.0/lib/features/campaign/applicate/applicate_process_sns_and_delivery_screen.dart#ApplicateProcessSnsAndDeliveryScreen [route-audit: app_live_entrypoint]`
  - `tagby-app-2.0/lib/features/main_tab/my_page/widgets/components/legacy_add_new_social_channel.dart#LegacyNaverModalSheet [route-audit: app_live_entrypoint]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `GET /influencer/sns`
  - Handler: `InfluencerInfoViewSet.influencer_sns`
  - Source: `tagby-api-2.0/tagby_api/views/influencer.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-app-2.0/lib/features/campaign/applicate/applicate_process_sns_and_delivery_screen.dart#ApplicateProcessSnsAndDeliveryScreen [route-audit: app_live_entrypoint]`
- `tagby-app-2.0/lib/features/main_tab/my_page/widgets/components/legacy_add_new_social_channel.dart#LegacyNaverModalSheet [route-audit: app_live_entrypoint]`

### App logic impact
- `tagby-app-2.0/lib/data/repository/remote/impl/influencer_repository.dart#getSns`
- `tagby-app-2.0/lib/features/campaign/applicate/applicate_process_sns_and_delivery_screen.dart`
- `tagby-app-2.0/lib/features/main_tab/my_page/widgets/components/legacy_add_new_social_channel.dart`
- `tagby-app-2.0/lib/features/main_tab/my_page/widgets/components/legacy_social_channel_card_square.dart`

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
