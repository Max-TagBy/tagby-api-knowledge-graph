# [API] POST /chat-room/{room_idx}/messages/biz

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Chat Room {Room Idx} Messages Biz |
| Method | `POST` |
| Path | `/chat-room/{room_idx}/messages/biz` |
| Current state | `active-provider` |
| Used by | `tagby-frontend` |
| Provided by | `tagby-async-2.0, tagby-backend` |
| Provider status | `multi-provider` |
| Migration status | `mapped` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `unknown_entrypoint` |
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/chat-room|domain: chat-room]]
- [[repos/tagby-async-2.0|tagby-async-2.0]]
- [[repos/tagby-backend|tagby-backend]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/chat-room|domain: chat-room]] | Endpoint first path segment |
| `repo` | [[repos/tagby-async-2.0|tagby-async-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `POST fastAsyncAPI.leaveChatRoom`
- API client file: `tagby-frontend/apps/tagby/src/api/chat/index.ts`
- Repository method(s): `leaveChatRoom`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/api/chat/index.ts#leaveChatRoom`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/api/chat/index.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `POST /chat-room/{room_idx}/messages/biz`
  - Handler: `get_chat_messages_for_adv`
  - Source: `tagby-backend/application/api/src/endpoint/chat/chat.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered

### tagby-async-2.0
- Route: `POST /chat-room/{room_idx}/messages/biz`
  - Handler: `get_chat_messages_for_adv`
  - Source: `tagby-async-2.0/src/endpoint/chat/chat.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-provider`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/api/chat/index.ts`

### App logic impact
- `tagby-frontend/apps/tagby/src/api/chat/index.ts#leaveChatRoom`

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
| `same-app-flow` | [[apis/API - GET chat-room biz unread|GET /chat-room/biz/unread]] | Same app repository method |
| `same-app-flow` | [[apis/API - DELETE chat rooms leave|DELETE /chat/rooms/leave/]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
