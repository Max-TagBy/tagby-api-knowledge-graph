# [API] POST /delivery-destination/{pk}

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Delivery Destination {Pk} |
| Method | `POST` |
| Path | `/delivery-destination/{pk}` |
| Current state | `used` |
| Used by | `tagby-app-2.0` |
| Provided by | `not discovered` |
| Provider status | `app-only` |
| Migration status | `missing-provider` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `unknown_entrypoint` |
| Confidence | `likely` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/delivery-destination|domain: delivery-destination]]
- [[repos/tagby-app-2.0|tagby-app-2.0]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/delivery-destination|domain: delivery-destination]] | Endpoint first path segment |
| `repo` | [[repos/tagby-app-2.0|tagby-app-2.0]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-app-2.0
- API client: `POST CommerceApi.putDeliveryEdit`
- API client file: `tagby-app-2.0/lib/data/network/api/commerce_api.dart`
- Repository method(s): `putDeliveryEdit`
- Repository caller(s):
  - `tagby-app-2.0/lib/data/repository/remote/impl/commerce_repository.dart#putDeliveryEdit`
- Business logic caller(s):
  - `tagby-app-2.0/lib/features/campaign/applicate/widgets/submit_button.dart`
- Screen/UI candidate(s):
  - not discovered
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- not discovered
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `used`
- Cleanup candidate: `none`

### App screen impact
- not discovered

### App logic impact
- `tagby-app-2.0/lib/data/repository/remote/impl/commerce_repository.dart#putDeliveryEdit`
- `tagby-app-2.0/lib/features/campaign/applicate/widgets/submit_button.dart`

### Backend impact
- not discovered

### Legacy impact
- not discovered

### Other provider impact
- not discovered

### Migration/alias signal
- No migration or alias signal discovered.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
