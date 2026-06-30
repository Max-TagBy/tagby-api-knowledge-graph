# [API] POST /chat-room/file/delete

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Chat Room File Delete |
| Method | `POST` |
| Path | `/chat-room/file/delete` |
| Current state | `active-provider` |
| Used by | `tagby-app-2.0` |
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
- API client: `POST ChatApi.postDeleteFile`
- API client file: `tagby-app-2.0/lib/data/network/api/chat_api.dart`
- Repository method(s): `postDeleteFile`
- Repository caller(s):
  - `tagby-app-2.0/lib/data/repository/remote/impl/chatting_repository.dart#postDeleteFile`
- Business logic caller(s):
  - `tagby-app-2.0/lib/features/chatting/chatting_bloc.dart`
- Screen/UI candidate(s):
  - not discovered
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `POST /chat-room/file/delete`
  - Handler: `inactive_file_obj_in_chat_room`
  - Source: `tagby-backend/application/api/src/endpoint/chat/chat.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered

### tagby-async-2.0
- Route: `POST /chat-room/file/delete`
  - Handler: `inactive_file_obj_in_chat_room`
  - Source: `tagby-async-2.0/src/endpoint/chat/chat.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-provider`
- Cleanup candidate: `none`

### App screen impact
- not discovered

### App logic impact
- `tagby-app-2.0/lib/data/repository/remote/impl/chatting_repository.dart#postDeleteFile`
- `tagby-app-2.0/lib/features/chatting/chatting_bloc.dart`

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
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
