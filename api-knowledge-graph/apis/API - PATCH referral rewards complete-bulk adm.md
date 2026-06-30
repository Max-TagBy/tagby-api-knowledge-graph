# [API] PATCH /referral/rewards/complete-bulk/adm

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Referral Rewards Complete Bulk Adm |
| Method | `PATCH` |
| Path | `/referral/rewards/complete-bulk/adm` |
| Current state | `active-backend` |
| Used by | `tagby-admin-front` |
| Provided by | `tagby-backend` |
| Provider status | `backend-only` |
| Migration status | `migrated` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `live_or_referenced` |
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/referral|domain: referral]]
- [[repos/tagby-admin-front|tagby-admin-front]]
- [[repos/tagby-backend|tagby-backend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/referral|domain: referral]] | Endpoint first path segment |
| `repo` | [[repos/tagby-admin-front|tagby-admin-front]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-admin-front
- API client: `PATCH asyncV2Api.bulkCompleteRewards`
- API client file: `tagby-admin-front/src/views/finance/referral-reward/list/composables/useReferralRewardApi.js`
- Repository method(s): `bulkCompleteRewards`
- Repository caller(s):
  - `tagby-admin-front/src/views/finance/referral-reward/list/composables/useReferralRewardApi.js#bulkCompleteRewards`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/finance/referral-reward/list/composables/useReferralRewardApi.js [route-audit: live_direct via finance-referral-reward-list]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `PATCH /referral/rewards/complete-bulk/adm`
  - Handler: `bulk_complete_referral_rewards`
  - Source: `tagby-backend/application/api/src/endpoint/referral/adm.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-backend`
- Cleanup candidate: `none`

### App screen impact
- `tagby-admin-front/src/views/finance/referral-reward/list/composables/useReferralRewardApi.js [route-audit: live_direct via finance-referral-reward-list]`

### App logic impact
- `tagby-admin-front/src/views/finance/referral-reward/list/composables/useReferralRewardApi.js#bulkCompleteRewards`

### Backend impact
- `tagby-backend/application/api/src/endpoint/referral/adm.py`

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
