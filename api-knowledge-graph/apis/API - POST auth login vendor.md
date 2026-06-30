# [API] POST /auth/login/vendor

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Auth Login Vendor |
| Method | `POST` |
| Path | `/auth/login/vendor` |
| Current state | `active-legacy` |
| Used by | `tagby-frontend` |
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
- [[domains/auth|domain: auth]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/auth|domain: auth]] | Endpoint first path segment |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `POST axios.login`
- API client file: `tagby-frontend/apps/tagby/src/views/Vendor/VendorLogin.vue`
- Repository method(s): `login`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/views/Vendor/VendorLogin.vue#login`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/views/Vendor/VendorLogin.vue`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `POST /auth/login/vendor`
  - Handler: `AuthViewSet.login_vendor`
  - Source: `tagby-api-2.0/tagby_api/views/auth.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/views/Vendor/VendorLogin.vue`

### App logic impact
- `tagby-frontend/apps/tagby/src/views/Vendor/VendorLogin.vue#login`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/auth.py`

### Other provider impact
- not discovered

### Migration/alias signal
- App flow appears migrated or aliased: `POST /auth/login/adm`.
- App flow appears migrated or aliased: `POST /auth/login/inf`.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `migration-counterpart` | [[apis/API - POST auth login adm|POST /auth/login/adm]] | `migrated-via-app-wrapper` from static migration scan |
| `migration-counterpart` | [[apis/API - POST auth login inf|POST /auth/login/inf]] | `migrated-via-app-wrapper` from static migration scan |
| `same-app-flow` | [[apis/API - POST api v3 facebook get_branded_token|POST /api/v3/facebook/get_branded_token]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST auth login adm|POST /auth/login/adm]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST auth login inf|POST /auth/login/inf]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST login|POST /login]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
