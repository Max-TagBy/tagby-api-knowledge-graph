# [API] GET /chat-room/list/inf

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Chat Room List Inf |
| Method | `GET` |
| Path | `/chat-room/list/inf` |
| Current state | `active-provider` |
| Used by | `tagby-app-2.0` |
| Provided by | `tagby-async-2.0, tagby-backend` |
| Provider status | `multi-provider` |
| Migration status | `mapped` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `mixed_needs_removal_review` |
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/chat-room|domain: chat-room]]
- [[repos/tagby-app-2.0|tagby-app-2.0]]
- [[repos/tagby-async-2.0|tagby-async-2.0]]
- [[repos/tagby-backend|tagby-backend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/chat-room|domain: chat-room]] | Endpoint first path segment |
| `repo` | [[repos/tagby-app-2.0|tagby-app-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-async-2.0|tagby-async-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-app-2.0
- API client: `GET ChatApi.getChatRooms`
- API client file: `tagby-app-2.0/lib/data/network/api/chat_api.dart`
- Repository method(s): `getChatRooms`
- Repository caller(s):
  - `tagby-app-2.0/lib/data/repository/remote/impl/chatting_repository.dart#getChatRooms`
- Business logic caller(s):
  - `tagby-app-2.0/lib/features/main_tab/alarm/chatting_list_screen.dart`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/applied_campaigns_screen.dart`
- Screen/UI candidate(s):
  - `tagby-app-2.0/lib/features/main_tab/alarm/chatting_list_screen.dart#ChattingListScreen [route-audit: app_live_entrypoint]`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/applied_campaigns_screen.dart#AppliedCampaignsChildScreen [route-audit: app_live_entrypoint]`
  - `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/applied_campaigns_screen.dart#AppliedCampaignsScreen [route-audit: app_dead_screen_candidate]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `GET /chat-room/list/inf`
  - Handler: `get_chat_rooms_for_inf`
  - Source: `tagby-backend/application/api/src/endpoint/chat/chat.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered

### tagby-async-2.0
- Route: `GET /chat-room/list/inf`
  - Handler: `get_chat_rooms_for_inf`
  - Source: `tagby-async-2.0/src/endpoint/chat/chat.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-provider`
- Cleanup candidate: `none`

### App screen impact
- `tagby-app-2.0/lib/features/main_tab/alarm/chatting_list_screen.dart#ChattingListScreen [route-audit: app_live_entrypoint]`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/applied_campaigns_screen.dart#AppliedCampaignsChildScreen [route-audit: app_live_entrypoint]`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/applied_campaigns_screen.dart#AppliedCampaignsScreen [route-audit: app_dead_screen_candidate]`

### App logic impact
- `tagby-app-2.0/lib/data/repository/remote/impl/chatting_repository.dart#getChatRooms`
- `tagby-app-2.0/lib/features/main_tab/alarm/chatting_list_screen.dart`
- `tagby-app-2.0/lib/features/main_tab/my_page/campaign_activity/applied_campaigns_screen.dart`

### Backend impact
- `tagby-backend/application/api/src/endpoint/chat/chat.py`

### Legacy impact
- not discovered

### Other provider impact
- `tagby-async-2.0/src/endpoint/chat/chat.py`

### Migration/alias signal
- Backend provider exists; no exact legacy provider was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `provider-alias` | [[apis/API - GET async chat-room inf list|GET /async/chat-room/inf/list]] | App endpoint maps to a different provider/API path |
<!-- AUTO:RELATED_APIS_END -->
