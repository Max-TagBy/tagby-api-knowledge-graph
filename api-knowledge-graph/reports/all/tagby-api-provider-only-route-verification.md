# tagby-api-2.0 미사용 후보 검토

Source report: `api-knowledge-graph/reports/all/tagby-api-provider-only-review.md`

이 문서는 `tagby-api-2.0` provider-only API를 프론트 4개 레포 기준으로 재검토해, `tagby-api-2.0` 정리 시 먼저 확인할 미사용 후보를 선별한 문서다.

검토 대상 프론트 레포:

- `tagby-frontend`
- `tagby-app-2.0`
- `tagby-commerce-2.0`
- `tagby-admin-front`

중요: 여기서 말하는 미사용 후보는 프론트 기준 후보이다. 외부 호출, 서버 간 호출, 결제 callback, webhook, cron, batch, 미스캔 클라이언트까지 없다는 뜻은 아니다. 삭제 전에는 반드시 운영 로그와 서버 내부 호출 여부를 추가 확인해야 한다.

## 판단 기준

| Verdict | Meaning |
| --- | --- |
| `route-confirmed-client-use` | 실제 프론트 라우트/화면에서 호출 증거가 있어 미사용 후보에서 제외한다. |
| `declared-not-route-proven` | 클라이언트 코드에 endpoint 선언은 있지만 실제 라우트/화면 호출은 증명되지 않았다. 미사용 후보로 본다. |
| `example-only` | 예제/데모 코드에만 있다. 미사용 후보로 본다. |
| `no-client-code-evidence` | 검토한 프론트 레포에서 endpoint 증거가 없다. 미사용 후보로 본다. |

## 미사용 후보 요약

| Field | Value |
| --- | ---: |
| APIs reviewed | `379` |
| 미사용 후보에서 제외 | `34` |
| 미사용 후보 - 선언만 있고 라우트 호출 미증명 | `49` |
| 미사용 후보 - 예제 코드에만 있음 | `3` |
| 미사용 후보 - 프론트 코드 증거 없음 | `293` |
| 미사용 후보 합계 | `345` |

## 미사용 후보에서 제외된 API By Repo

| Repo | API count |
| --- | ---: |
| `tagby-app-2.0` | `6` |
| `tagby-frontend` | `27` |
| `tagby-commerce-2.0` | `1` |

## 수동 보정

자동 스캔 후 애매한 endpoint-string hit를 수동으로 재확인했다. Flutter legacy 실제 사용 화면, 결제 callback URL, 프론트 route URL 문자열이 섞여 있었기 때문이다. 위 요약에는 아래 보정 결과가 반영되어 있다.

### 미사용 후보에서 제외

| API | Reason | Evidence |
| --- | --- | --- |
| `ANY /nicepay/post-process/mobile/refactory/` | Payment callback URL configured by a routed commerce checkout component. | `tagby-commerce-2.0/src/components/Nicepay/NicepayForm.vue:86` |
| `GET /cart/inf` | Direct API call inside `LegacyMarketDetailScreen`; route exposure audit marks `LegacyMarketDetailRoute` as actually used. | `tagby-app-2.0/lib/features/main_tab/market/screen/legacy_market_detail_screen.dart:428`; `tagby-app-2.0/docs/route-exposure-audit-2026-06-24.md` |
| `POST /product/detail/inf` | Direct API call inside `LegacyMarketDetailScreen`; route exposure audit marks `LegacyMarketDetailRoute` as actually used. | `tagby-app-2.0/lib/features/main_tab/market/screen/legacy_market_detail_screen.dart:126` |
| `POST /product/list/best-selling` | Direct API call inside `BestSellingScreen`; `BestSellingRoute` is in the active home tab route set. | `tagby-app-2.0/lib/features/main_tab/home/best/best_selling_screen.dart:61`; `tagby-app-2.0/lib/features/main_tab/main_tab_bloc.dart:86` |
| `POST /product/list/recent-register` | Direct API call inside `RecentRegisteredItemScreen`; `RecentRegisteredItemRoute` is an app router route and appears in the route exposure audit. | `tagby-app-2.0/lib/features/main_tab/home/recent_registered_item_screen.dart:49`; `tagby-app-2.0/lib/route/app_router.dart:481` |

### 미사용 후보 유지

| API | Reason | Evidence |
| --- | --- | --- |
| `POST /order/calculate` | The routed commerce screen calls `/commerce/order/calculate`; `/order/calculate` only appears in an error-log string. | `tagby-commerce-2.0/src/views/OrderPage.vue:1276`, `tagby-commerce-2.0/src/views/OrderPage.vue:1327` |
| `POST /recommend/` | Hits are front navigation/route URLs, not API calls to `/recommend/`. | `tagby-frontend/apps/tagby/src/router/routes/adv.ts:281`, `tagby-frontend/apps/tagby/src/components/tools/hooks/useContentMarketingTools.ts:65` |

## 미사용 후보에서 제외된 API

| API | Route evidence |
| --- | --- |
| `ANY /campaign-apply/select-inf/temp/` | `tagby-frontend/apps/tagby/src/api/campaign/manage/select.ts:285`<br>symbol `selectTemp`<br>used by `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Compt/v2/Select.vue`, `tagby-frontend/apps/tagby/src/components/Campaign/Manage/SimpleRecruit/v2/Select.vue`<br>status `export_used_from_route_reachable_code` |
| `ANY /campaign/inf-evaluation/` | `tagby-frontend/apps/tagby/src/api/campaign/manage/posting.ts:124`<br>symbol `rateInfluencer`<br>used by `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Components/Posting/RatingForm.vue`<br>status `export_used_from_route_reachable_code` |
| `ANY /link/follow/code/issue/flw/` | `tagby-frontend/apps/link/apis/subscription/index.ts:47`<br>symbol `requestSubsListVerifiactionCode`<br>used by `tagby-frontend/apps/link/components/subscription-list/step/InputPhoneNumber.vue`, `tagby-frontend/apps/link/components/subscription-list/step/AuthPhoneCode.vue`<br>status `export_used_from_route_reachable_code` |
| `ANY /link/follow/register/` | `tagby-frontend/apps/link/apis/subscription/index.ts:32`<br>symbol `verifySubscribeCode`<br>used by `tagby-frontend/apps/link/components/subscribe/step/AuthPhoneCode.vue`<br>status `export_used_from_route_reachable_code` |
| `ANY /link/follow/register/code/issue/` | `tagby-frontend/apps/link/apis/subscription/index.ts:13`<br>symbol `requestSubscribeVerifiactionCode`<br>used by `tagby-frontend/apps/link/components/subscribe/step/AuthPhoneCode.vue`, `tagby-frontend/apps/link/components/subscribe/step/InputPhoneNumber.vue`<br>status `export_used_from_route_reachable_code` |
| `ANY /link/follow/remove/` | `tagby-frontend/apps/link/apis/subscription/index.ts:82`<br>symbol `requestUnsubscribe`<br>used by `tagby-frontend/apps/link/components/subscription-list/step/UserSubscriptionList.vue`<br>status `export_used_from_route_reachable_code` |
| `ANY /link/link/inf/` | `tagby-frontend/apps/link/apis/link/index.ts:236`<br>symbol `createLink`<br>used by `tagby-frontend/apps/link/pages/link/add.vue`, `tagby-frontend/apps/link/pages/video/add.vue`<br>status `export_used_from_route_reachable_code` |
| `ANY /link/link/move-seq/inf/` | `tagby-frontend/apps/link/apis/link/index.ts:331`<br>symbol `changeLinkOrder`<br>used by `tagby-frontend/apps/link/components/admin/DraggableLinkList.vue`<br>status `export_used_from_route_reachable_code` |
| `ANY /link/notice/inf/` | `tagby-frontend/apps/link/apis/notice/index.ts:43`<br>symbol `requestSetNotice`<br>used by `tagby-frontend/apps/link/components/admin/notice/NoticeModal.vue`<br>status `export_used_from_route_reachable_code` |
| `GET /biz/business/detail` | `tagby-frontend/apps/tagby/src/api/account/account.ts:131`<br>symbol `getBizBusinessInfo`<br>used by `tagby-frontend/apps/tagby/src/components/mypage/Business.vue`<br>status `export_used_from_route_reachable_code` |
| `GET /biz/caution/count` | `tagby-frontend/apps/tagby/src/api/account/penalty.ts:38`<br>symbol `getPenaltySummary`<br>used by `tagby-frontend/apps/tagby/src/store/index.ts`<br>status `export_used_from_route_reachable_code` |
| `GET /campaign-guide/` | `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Components/Guide/CommonGuideUpload.vue:218`<br>status `route_component_or_dependency_api_call`<br>`tagby-frontend/apps/tagby/src/components/Campaign/Manage/Components/Guide/InfoTable.vue:484`<br>status `route_component_or_dependency_api_call`<br>`tagby-frontend/apps/tagby/src/components/Campaign/Manage/Components/Guide/CommonPostingUpload.vue:457`<br>status `route_component_or_dependency_api_call` |
| `GET /campaign-item/{pk}` | `tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/Question/BasicItems/OfferItem.vue:284`<br>status `route_component_or_dependency_api_call`<br>`tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/SimpleRecruit/Question/BasicItems/OfferItem.vue:136`<br>status `route_component_or_dependency_api_call` |
| `GET /campaign/statistics/naver-keywords-detail` | `tagby-frontend/apps/tagby/src/api/campaign/manage/statistics/keyword.ts:81`<br>symbol `getBlogKeywordDetail`<br>used by `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Components/Statistics/hooks/useBlogKeywordsData.ts`<br>status `export_used_from_route_reachable_code` |
| `GET /campaign/statistics/naver-keywords-timeline` | `tagby-frontend/apps/tagby/src/api/campaign/manage/statistics/keyword.ts:20`<br>symbol `getBlogKeywordTimeline`<br>used by `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Components/Statistics/hooks/useBlogKeywordsData.ts`<br>status `export_used_from_route_reachable_code` |
| `GET /inf-recommend/available` | `tagby-frontend/apps/tagby/src/api/influencer/recommend.ts:80`<br>symbol `checkRecommendAvailable`<br>used by `tagby-frontend/apps/tagby/src/views/instant/recommend/RecommendSearch.vue`<br>status `export_used_from_route_reachable_code` |
| `GET /inf-recommend/first-searched-at` | `tagby-frontend/apps/tagby/src/api/influencer/recommend.ts:93`<br>symbol `getFirstSearchedAt`<br>used by `tagby-frontend/apps/tagby/src/views/instant/recommend/RecommendList.vue`<br>status `export_used_from_route_reachable_code` |
| `GET /inf-recommend/result-detail` | `tagby-frontend/apps/tagby/src/api/influencer/recommend.ts:121`<br>symbol `getRecommendDetail`<br>used by `tagby-frontend/apps/tagby/src/views/instant/recommend/RecommendShare.vue`, `tagby-frontend/apps/tagby/src/views/instant/recommend/RecommendDetail.vue`<br>status `export_used_from_route_reachable_code` |
| `GET /inf-recommend/result-list` | `tagby-frontend/apps/tagby/src/api/influencer/recommend.ts:108`<br>symbol `getRecommendList`<br>used by `tagby-frontend/apps/tagby/src/views/instant/recommend/RecommendList.vue`<br>status `export_used_from_route_reachable_code` |
| `GET /myshop/product` | `tagby-app-2.0/lib/features/main_tab/market/screen/market_screen.dart:932`<br>status `app_route_exposure_actual` |
| `GET /naver-search/result-list` | `tagby-frontend/apps/tagby/src/api/instant/keyword-ranking/index.ts:95`<br>symbol `getReportList`<br>used by `tagby-frontend/apps/tagby/src/views/instant/posting-ranking/list.vue`, `tagby-frontend/apps/tagby/src/views/instant/keyword-ranking/list.vue`<br>status `export_used_from_route_reachable_code` |
| `POST /campaign-apply/select/temp` | `tagby-frontend/apps/tagby/src/api/campaign/manage/select.ts:286`<br>symbol `selectTemp`<br>used by `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Compt/v2/Select.vue`, `tagby-frontend/apps/tagby/src/components/Campaign/Manage/SimpleRecruit/v2/Select.vue`<br>status `export_used_from_route_reachable_code` |
| `POST /campaign-item/` | `tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/Question/BasicItems/OfferItem.vue:223`<br>status `route_component_or_dependency_api_call`<br>`tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/SimpleRecruit/Question/BasicItems/OfferItem.vue:124`<br>status `route_component_or_dependency_api_call` |
| `POST /campaign-order/` | `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Compt/Delivery.vue:547`<br>status `route_component_or_dependency_api_call`<br>`tagby-frontend/apps/tagby/src/components/Campaign/Manage/SimpleRecruit/Delivery.vue:547`<br>status `route_component_or_dependency_api_call` |
| `POST /inf-recommend/create-job` | `tagby-frontend/apps/tagby/src/api/influencer/recommend.ts:137`<br>symbol `searchRecommendInf`<br>used by `tagby-frontend/apps/tagby/src/views/instant/recommend/RecommendSearch.vue`<br>status `export_used_from_route_reachable_code` |
| `POST /inf-recommend/delete-all-result` | `tagby-frontend/apps/tagby/src/api/influencer/recommend.ts:159`<br>symbol `deleteAllResult`<br>used by `tagby-frontend/apps/tagby/src/views/instant/recommend/RecommendList.vue`<br>status `export_used_from_route_reachable_code` |
| `POST /inf-recommend/delete-result` | `tagby-frontend/apps/tagby/src/api/influencer/recommend.ts:149`<br>symbol `deleteResult`<br>used by `tagby-frontend/apps/tagby/src/views/instant/recommend/RecommendList.vue`, `tagby-frontend/apps/tagby/src/views/instant/recommend/RecommendDetail.vue`<br>status `export_used_from_route_reachable_code` |
| `POST /influencer/withdraw/reason` | `tagby-frontend/apps/link/apis/auth/withdrawal.ts:121`<br>symbol `fetchSendWithdrawalReason`<br>used by `tagby-frontend/apps/link/stores/withdrawal.ts`<br>status `export_used_from_route_reachable_code` |
| `POST /product/list/inf` | `tagby-app-2.0/lib/features/main_tab/market/screen/market_screen.dart:100`<br>status `app_route_exposure_actual` |

## 미사용 후보 - 선언만 있고 라우트 호출 미증명

아래 API는 클라이언트 코드에 endpoint 문자열 또는 wrapper 선언은 있지만, 실제 프론트 라우트/화면에서 호출된다는 증거가 확인되지 않았다. 담당자가 별도 route, interaction, dynamic call path를 확인하기 전까지는 미사용 후보로 본다.

| API | Evidence |
| --- | --- |
| `ANY /check-ssn/inf/` | `tagby-app-2.0/lib/data/network/api_getters.dart:32`<br>status `app_wrapper_or_unmapped_screen` |
| `ANY /naverpay/pre-process/` | `tagby-app-2.0/lib/data/network/api_getters.dart:46`<br>status `app_wrapper_or_unmapped_screen` |
| `ANY /notification/inf/list/` | `tagby-app-2.0/lib/data/global/app_state_provider.dart:89`<br>status `app_wrapper_or_unmapped_screen` |
| `ANY /notification/inf/read/` | `tagby-app-2.0/lib/common/constant/constants.dart:250`<br>status `app_wrapper_or_unmapped_screen`<br>`tagby-app-2.0/lib/data/network/end_point/end_point.dart:95`<br>status `app_wrapper_or_unmapped_screen` |
| `ANY /notification/inf/short-message/list/` | `tagby-app-2.0/lib/common/constant/constants.dart:236`<br>status `app_wrapper_or_unmapped_screen`<br>`tagby-app-2.0/lib/data/network/end_point/end_point.dart:96`<br>status `app_wrapper_or_unmapped_screen` |
| `ANY /notification/inf/unread-count/` | `tagby-app-2.0/lib/data/global/app_state_provider.dart:73`<br>status `app_wrapper_or_unmapped_screen` |
| `GET /biz/devices` | `tagby-frontend/apps/tagby/src/api/account/device.ts:16`<br>symbol `getDeviceList`<br>status `endpoint_declared_no_route_call_proof` |
| `GET /campaign-suggest/inf/list` | `tagby-app-2.0/lib/common/constant/constants.dart:302`<br>status `app_wrapper_or_unmapped_screen`<br>`tagby-app-2.0/lib/common/constant/urls_const.dart:66`<br>status `app_wrapper_or_unmapped_screen` |
| `GET /campaign/compt/list` | `tagby-app-2.0/lib/common/constant/constants.dart:229`<br>status `app_wrapper_or_unmapped_screen`<br>`tagby-app-2.0/lib/data/network/end_point/end_point.dart:66`<br>status `app_wrapper_or_unmapped_screen`<br>`tagby-admin-front/src/router/tagby/campaign.js:3`<br>status `admin_route_not_mapped` |
| `GET /campaign/compt/recruit-list` | `tagby-app-2.0/lib/common/constant/constants.dart:235`<br>status `app_wrapper_or_unmapped_screen`<br>`tagby-app-2.0/lib/data/network/end_point/end_point.dart:69`<br>status `app_wrapper_or_unmapped_screen` |
| `GET /campaign/expg/list` | `tagby-app-2.0/lib/common/constant/constants.dart:230`<br>status `app_wrapper_or_unmapped_screen`<br>`tagby-app-2.0/lib/data/network/end_point/end_point.dart:63`<br>status `app_wrapper_or_unmapped_screen`<br>`tagby-admin-front/src/router/tagby/campaign.js:76`<br>status `admin_route_not_mapped` |
| `GET /campaign/inf/my-campaign` | `tagby-app-2.0/lib/data/network/end_point/end_point.dart:64`<br>status `app_wrapper_or_unmapped_screen` |
| `GET /campaign/statistics/naver-keywords-avg` | `tagby-frontend/apps/tagby/src/api/campaign/manage/statistics/keyword.ts:52`<br>symbol `getPostingBlogRanking`<br>status `endpoint_declared_no_route_call_proof` |
| `GET /cash-receipt/inf` | `tagby-app-2.0/lib/data/network/api_getters.dart:45`<br>status `app_wrapper_or_unmapped_screen` |
| `GET /influencer/agree-log` | `tagby-app-2.0/lib/data/network/api_getters.dart:22`<br>status `app_wrapper_or_unmapped_screen` |
| `GET /influencer/device-token/check` | `tagby-app-2.0/.dev_env:7`<br>status `app_wrapper_or_unmapped_screen`<br>`tagby-app-2.0/.live_env:6`<br>status `app_wrapper_or_unmapped_screen`<br>`tagby-app-2.0/.env:6`<br>status `app_wrapper_or_unmapped_screen`<br>+3 more |
| `GET /influencer/get-login` | `tagby-app-2.0/lib/data/network/api_getters.dart:23`<br>status `app_wrapper_or_unmapped_screen` |
| `GET /info/app-version` | `tagby-app-2.0/lib/common/constant/constants.dart:259`<br>status `app_wrapper_or_unmapped_screen`<br>`tagby-app-2.0/lib/data/network/end_point/end_point.dart:112`<br>status `app_wrapper_or_unmapped_screen` |
| `GET /manage/compt-re/apply-detail-excel` | `tagby-admin-front/src/store/tagby/comptRe.js:868`<br>status `admin_route_not_mapped` |
| `GET /order/inf` | `tagby-app-2.0/lib/data/network/api_getters.dart:42`<br>status `app_wrapper_or_unmapped_screen` |
| `GET /point/inf/list` | `tagby-app-2.0/lib/data/network/api_getters.dart:34`<br>status `app_wrapper_or_unmapped_screen` |
| `GET /point_exchange/inf` | `tagby-app-2.0/lib/data/network/api_getters.dart:26`<br>status `app_wrapper_or_unmapped_screen` |
| `GET /posting-confirm/expg-campaign/inf/manage` | `tagby-app-2.0/lib/common/constant/urls_const.dart:78`<br>status `app_wrapper_or_unmapped_screen` |
| `GET /recommend/list` | `tagby-app-2.0/lib/common/constant/constants.dart:227`<br>status `app_wrapper_or_unmapped_screen`<br>`tagby-app-2.0/lib/data/network/end_point/end_point.dart:110`<br>status `app_wrapper_or_unmapped_screen` |
| `GET /resolution/claim/list/inf` | `tagby-app-2.0/lib/common/constant/constants.dart:243`<br>status `app_wrapper_or_unmapped_screen`<br>`tagby-app-2.0/lib/data/network/end_point/end_point.dart:100`<br>status `app_wrapper_or_unmapped_screen` |
| `GET /resolution/claim/unseen-count` | `tagby-app-2.0/lib/common/constant/constants.dart:277`<br>status `app_wrapper_or_unmapped_screen`<br>`tagby-app-2.0/lib/data/network/end_point/end_point.dart:101`<br>status `app_wrapper_or_unmapped_screen` |
| `GET /resolution/claim/{pk}/detail/inf` | `tagby-app-2.0/lib/common/constant/constants.dart:253`<br>status `app_wrapper_or_unmapped_screen`<br>`tagby-app-2.0/lib/data/network/end_point/end_point.dart:105`<br>status `app_wrapper_or_unmapped_screen` |
| `GET /sns/info` | `tagby-app-2.0/lib/data/network/api_getters.dart:17`<br>status `app_wrapper_or_unmapped_screen` |
| `GET /sns/list` | `tagby-app-2.0/lib/common/constant/constants.dart:228`<br>status `app_wrapper_or_unmapped_screen`<br>`tagby-app-2.0/lib/data/network/api_getters.dart:16`<br>status `app_wrapper_or_unmapped_screen`<br>`tagby-app-2.0/lib/data/network/end_point/end_point.dart:109`<br>status `app_wrapper_or_unmapped_screen` |
| `POST /auth/login/tester` | `tagby-app-2.0/lib/features/launch/sign_up/screen/input_phone_screen.dart:380`<br>status `app_wrapper_or_unmapped_screen` |
| `POST /delivery-destination/` | `tagby-app-2.0/lib/common/constant/urls_const.dart:87`<br>status `app_wrapper_or_unmapped_screen`<br>`tagby-app-2.0/lib/data/network/api_getters.dart:28`<br>status `app_wrapper_or_unmapped_screen`<br>`tagby-app-2.0/lib/data/network/api/commerce_api.g.dart:41`<br>status `app_wrapper_or_unmapped_screen` |
| `POST /delivery/change-address/inf` | `tagby-app-2.0/lib/common/constant/constants.dart:239`<br>status `app_wrapper_or_unmapped_screen`<br>`tagby-app-2.0/lib/data/network/end_point/end_point.dart:80`<br>status `app_wrapper_or_unmapped_screen` |
| `POST /expg-order/inf` | `tagby-app-2.0/lib/data/network/api_getters.dart:38`<br>status `app_wrapper_or_unmapped_screen` |
| `POST /expg-order/inf/calculate` | `tagby-app-2.0/lib/data/network/api_getters.dart:39`<br>status `app_wrapper_or_unmapped_screen` |
| `POST /expg-order/inf/cancel` | `tagby-app-2.0/lib/common/constant/constants.dart:238`<br>status `app_wrapper_or_unmapped_screen` |
| `POST /manage/compt/` | `tagby-admin-front/src/views/campaign/CampaignStoreModule.js:53`<br>status `admin_route_not_mapped`<br>`tagby-admin-front/src/store/tagby/compt.js:10`<br>status `admin_route_not_mapped` |
| `POST /order/calculate` | `tagby-commerce-2.0/src/views/OrderPage.vue:1327`<br>status `endpoint_declared_no_route_call_proof` |
| `POST /order/calculate/inf` | `tagby-app-2.0/lib/data/network/api_getters.dart:41`<br>status `app_wrapper_or_unmapped_screen` |
| `POST /order/cancel/inf` | `tagby-app-2.0/lib/common/constant/constants.dart:237`<br>status `app_wrapper_or_unmapped_screen`<br>`tagby-app-2.0/lib/data/network/end_point/end_point.dart:111`<br>status `app_wrapper_or_unmapped_screen` |
| `POST /order/pay/inf` | `tagby-app-2.0/lib/data/network/api_getters.dart:43`<br>status `app_wrapper_or_unmapped_screen` |
| `POST /recommend/` | `tagby-frontend/apps/tagby/vite.config.js:45`<br>symbol `process_env`<br>status `endpoint_declared_no_route_call_proof`<br>`tagby-frontend/apps/tagby/src/components/common/design-system/organisms/navigation/LandingGNBSubMenus.vue:90`<br>status `endpoint_declared_no_route_call_proof`<br>`tagby-frontend/apps/tagby/src/views/tools/instagram/dm/detail.vue:589`<br>symbol `onResume`<br>status `endpoint_declared_no_route_call_proof`<br>+2 more |
| `POST /resolution/claim-detail-request/{pk}/submit` | `tagby-app-2.0/lib/common/constant/constants.dart:273`<br>status `app_wrapper_or_unmapped_screen`<br>`tagby-app-2.0/lib/data/network/end_point/end_point.dart:106`<br>status `app_wrapper_or_unmapped_screen` |
| `POST /resolution/claim/` | `tagby-app-2.0/lib/common/constant/constants.dart:244`<br>status `app_wrapper_or_unmapped_screen`<br>`tagby-app-2.0/lib/data/network/end_point/end_point.dart:99`<br>status `app_wrapper_or_unmapped_screen` |
| `POST /resolution/claim/{pk}/create-objection` | `tagby-app-2.0/lib/common/constant/constants.dart:246`<br>status `app_wrapper_or_unmapped_screen`<br>`tagby-app-2.0/lib/data/network/end_point/end_point.dart:104`<br>status `app_wrapper_or_unmapped_screen` |
| `POST /resolution/claim/{pk}/perform-action` | `tagby-app-2.0/lib/common/constant/constants.dart:281`<br>status `app_wrapper_or_unmapped_screen`<br>`tagby-app-2.0/lib/data/network/end_point/end_point.dart:103`<br>status `app_wrapper_or_unmapped_screen` |
| `POST /sns/verify-youtube-handle/inf` | `tagby-app-2.0/lib/common/constant/urls_const.dart:191`<br>status `app_wrapper_or_unmapped_screen`<br>`tagby-app-2.0/lib/data/network/api/sns_api.g.dart:183`<br>status `app_wrapper_or_unmapped_screen` |
| `PUT /campaign-item/v2/update` | `tagby-frontend/apps/tagby/src/api/campaign/create/index.ts:325`<br>symbol `putCampaignItem`<br>status `endpoint_declared_no_route_call_proof` |
| `PUT /influencer/del-login` | `tagby-app-2.0/lib/data/network/api_getters.dart:25`<br>status `app_wrapper_or_unmapped_screen` |
| `PUT /payment/billing/password/inf` | `tagby-app-2.0/lib/data/network/api_getters.dart:37`<br>status `app_wrapper_or_unmapped_screen` |

## 미사용 후보 - 예제 코드에만 있음

| API | Evidence |
| --- | --- |
| `ANY /nicepay/post-process/mobile/` | `tagby-commerce-2.0/src/components/Example/NicepayAuthPay.vue:115`<br>status `example_only` |
| `POST /auth/change-pwd/adm` | `tagby-admin-front/src/views/example/pages/authentication/ResetPassword-v2.vue:239`<br>status `example_only` |
| `POST /manage/admin/reset-password` | `tagby-admin-front/src/views/example/pages/authentication/ForgotPassword.vue:138`<br>status `example_only` |

## 미사용 후보 - 프론트 코드 증거 없음

검토한 프론트 레포에서 endpoint 증거가 확인되지 않았다. 이 그룹이 `tagby-api-2.0` 정리 검토의 1순위 후보다.

| API | Provider handler | Source |
| --- | --- | --- |
| `ANY /biz/onboarding-join/` | `register_campaign_onboarding` | `tagby-api-2.0/tagby_api/config/urls.py` |
| `ANY /biz/onboarding-login/` | `get_token_adv_onboarding` | `tagby-api-2.0/tagby_api/config/urls.py` |
| `ANY /campaign-apply/quit-inf/` | `answer_campaign_quit_request` | `tagby-api-2.0/tagby_api/config/urls.py` |
| `ANY /campaign-apply/v3/list/` | `get_applyer_list_v3` | `tagby-api-2.0/tagby_api/config/urls.py` |
| `ANY /campaign-link/campaign/` | `get_campaign_idx_from_shorten_url` | `tagby-api-2.0/tagby_api/config/urls.py` |
| `ANY /campaign-link/check/` | `check_enter_code_with_shorten_url` | `tagby-api-2.0/tagby_api/config/urls.py` |
| `ANY /charge/campaign-reward/daily/` | `campaign_reward_daily_charge` | `tagby-api-2.0/tagby_api/config/urls.py` |
| `ANY /instagram/follow-auth/` | `FollowAuthView.as_view` | `tagby-api-2.0/tagby_api/config/urls.py` |
| `ANY /instagram/follow-auth/sns/` | `FollowAuthSnsView.as_view` | `tagby-api-2.0/tagby_api/config/urls.py` |
| `ANY /naverpay/post-process/` | `naverpay_post_process` | `tagby-api-2.0/tagby_api/config/urls.py` |
| `ANY /nicepay/post-process/` | `web_nicepay_post_process` | `tagby-api-2.0/tagby_api/config/urls.py` |
| `ANY /nicepay/signature/` | `get_nicepay_auth_signature` | `tagby-api-2.0/tagby_api/config/urls.py` |
| `ANY /product/discount-code/` | `CodeDiscountProductView.as_view` | `tagby-api-2.0/tagby_api/config/urls.py` |
| `ANY /real-name-auth/progress/` | `real_name_auth_progress` | `tagby-api-2.0/tagby_api/config/urls.py` |
| `ANY /real-name-auth/result/<int:inf_idx>/<req_no>/` | `real_name_auth_result` | `tagby-api-2.0/tagby_api/config/urls.py` |
| `ANY /sns/auth/success/` | `auth_success` | `tagby-api-2.0/tagby_api/config/urls.py` |
| `ANY /sns/instagram/biz-info/` | `get_insta_biz_info_inf` | `tagby-api-2.0/tagby_api/config/urls.py` |
| `ANY /tagbot/interactivity/` | `interactivity.take_request` | `tagby-api-2.0/tagby_api/config/urls.py` |
| `ANY /tagbot/slash-command/` | `slash_command.take_request` | `tagby-api-2.0/tagby_api/config/urls.py` |
| `ANY /v2/campaign-apply/select-inf/` | `select_influencers` | `tagby-api-2.0/tagby_api/config/urls.py` |
| `ANY /v2/subscription-product/biz/` | `AdvertiserSubscriptionProductView.as_view` | `tagby-api-2.0/tagby_api/config/urls.py` |
| `DELETE /bank/inf/delete` | `BankInfoViewset.delete_bank_info_inf` | `tagby-api-2.0/tagby_api/views/bank/bank.py` |
| `GET /banner/list/main` | `BannerInfoViewSet.get_banner_list` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `GET /banner/v2/` | `BannerViewSet.list` | `tagby-api-2.0/tagby_api/views/app_widget/banner.py` |
| `GET /biz/check-join-code` | `AdvertiserInfoViewSet.check_join_code_adv` | `tagby-api-2.0/tagby_api/views/advertiser.py` |
| `GET /biz/deposit/list` | `AdvertiserInfoViewSet.get_deposit_list` | `tagby-api-2.0/tagby_api/views/advertiser.py` |
| `GET /biz/me` | `AdvertiserInfoViewSet.me` | `tagby-api-2.0/tagby_api/views/advertiser.py` |
| `GET /biz/popup/pending` | `AdvertiserInfoViewSet.get_pending_campaign_popup` | `tagby-api-2.0/tagby_api/views/advertiser.py` |
| `GET /biz/popup/pending/read` | `AdvertiserInfoViewSet.read_pending_campaign_popup` | `tagby-api-2.0/tagby_api/views/advertiser.py` |
| `GET /campaign-apply/{pk}` | `CampaignApplyViewSet.retrieve, CampaignApplyViewSet.update` | `tagby-api-2.0/tagby_api/views/campaign/campaign_manage.py` |
| `GET /campaign-guide/v2/list` | `CampaignGuideInfoViewSet.get_guide_list_v2` | `tagby-api-2.0/tagby_api/views/campaign/campaign_manage.py` |
| `GET /campaign-guide/{pk}` | `CampaignGuideInfoViewSet.retrieve, CampaignGuideInfoViewSet.update` | `tagby-api-2.0/tagby_api/views/campaign/campaign_manage.py` |
| `GET /campaign-item/category/list` | `CampaignItemViewSet.get_category_list` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `GET /campaign-question/{pk}` | `CampaignQuestionViewSet.retrieve, CampaignQuestionViewSet.update` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `GET /campaign/biz/chat-messages` | `CampaignViewSet.get_campaign_chat_messages_for_adv` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `GET /campaign/biz/dashboard` | `CampaignViewSet.adv_campaign_list_for_dashboard` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `GET /campaign/compt/list/biz` | `CampaignViewSet.get_all_compt_campaign_list` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `GET /campaign/compt/list/v2` | `CampaignViewSet.get_compt_campaign_list_v2` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `GET /campaign/compt/share/list` | `CampaignViewSet.get_all_compt_campaign_list_v2` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `GET /campaign/expg/list/biz` | `CampaignViewSet.get_all_expg_campaign_list` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `GET /campaign/expg/list/v2` | `CampaignViewSet.get_expg_campaign_list_v2` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `GET /campaign/expg/list/v2/biz` | `CampaignViewSet.get_all_expg_campaign_list_public` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `GET /campaign/list/weekly-registered` | `CampaignViewSet.register_weekly_campaign_list` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `GET /campaign/purchase-review/list/biz` | `CampaignViewSet.get_all_purchase_review_campaign_list` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `GET /campaign/simple-recruit/list/biz` | `CampaignViewSet.get_all_simple_recruit_campaign_list` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `GET /campaign/statistics/naver-keywords-avg/share` | `CampaignViewSet.get_posting_keyword_statistics_adv_share` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `GET /campaign/statistics/naver-keywords-detail/share` | `CampaignViewSet.statistics_naver_keywords_detail_share` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `GET /campaign/statistics/naver-keywords-timeline/share` | `CampaignViewSet.statistics_naver_keywords_timeline_share` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `GET /campaign/{pk}/inf/v2` | `CampaignViewSet.get_campaign_info_for_inf_v2` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `GET /commerce/banner` | `MyshopInfoViewset.get_commerce_banners` | `tagby-api-2.0/tagby_api/views/commerce/myshop.py` |
| `GET /commerce/markets/` | `MarketViewSet.list` | `tagby-api-2.0/tagby_api/views/commerce/product.py` |
| `GET /exp-product/stock` | `ExpProductInfoViewSet.get_exp_stock_count` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `GET /exp-product/{pk}/online-coupon/download` | `ExpProductInfoViewSet.download_online_coupon_using_file` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `GET /exp-shipment-place/list` | `ExpShipmentPlaceViewSet.get_list` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `GET /expg-order/biz/coupon/list` | `ExpOrderInfoViewSet.get_coupon_list_for_advertiser` | `tagby-api-2.0/tagby_api/views/campaign/exp_campaign_manage.py` |
| `GET /expg-order/biz/list` | `ExpOrderInfoViewSet.get_order_list_for_advertiser` | `tagby-api-2.0/tagby_api/views/campaign/exp_campaign_manage.py` |
| `GET /expg-order/estimate` | `ExpOrderInfoViewSet.get_estimate_list_for_adv` | `tagby-api-2.0/tagby_api/views/campaign/exp_campaign_manage.py` |
| `GET /expg-order/estimate/v2` | `ExpOrderInfoViewSet.get_estimate_list_for_adv_v2` | `tagby-api-2.0/tagby_api/views/campaign/exp_campaign_manage.py` |
| `GET /expg-order/{pk}/detail` | `ExpOrderInfoViewSet.get_order_detail_for_influencer` | `tagby-api-2.0/tagby_api/views/campaign/exp_campaign_manage.py` |
| `GET /influencer/notification` | `InfluencerInfoViewSet.notification` | `tagby-api-2.0/tagby_api/views/influencer.py` |
| `GET /info/category` | `InfoViewSet.category` | `tagby-api-2.0/tagby_api/views/info.py` |
| `GET /info/fee` | `InfoViewSet.get_fees` | `tagby-api-2.0/tagby_api/views/info.py` |
| `GET /info/update-content` | `InfoViewSet.get_update_content_info` | `tagby-api-2.0/tagby_api/views/info.py` |
| `GET /instagram/follow-auth/info/new-user/inf` | `FollowAuthInfInfoView.new_user_count` | `tagby-api-2.0/tagby_api/views/sns/instagram/follow_auth.py` |
| `GET /manage/admin/detail` | `AdminViewSet.adm_detail` | `tagby-api-2.0/tagby_api/views/admin/admin.py` |
| `GET /manage/advertiser/{pk}/monthly-subscription` | `AdvertiserAdminViewSet.get_monthly_scbscription` | `tagby-api-2.0/tagby_api/views/admin/advertiser.py` |
| `GET /manage/advertiser/{pk}/paug-subscription` | `AdvertiserAdminViewSet.get_paug_scbscription` | `tagby-api-2.0/tagby_api/views/admin/advertiser.py` |
| `GET /manage/commerce/myshop/statistics` | `CommerceAdminViewset.get_myshop_statistics` | `tagby-api-2.0/tagby_api/views/admin/commerce.py` |
| `GET /manage/compt-re/extendable-chat-room-list` | `ComptReAdminViewSet.get_extendable_chat_room_list` | `tagby-api-2.0/tagby_api/views/admin/compt_re.py` |
| `GET /manage/compt/destination` | `ComptAdminViewSet.get_destination` | `tagby-api-2.0/tagby_api/views/admin/compt.py` |
| `GET /manage/compt/sns` | `ComptAdminViewSet.get_sns_list` | `tagby-api-2.0/tagby_api/views/admin/compt.py` |
| `GET /manage/compt/{pk}/claim` | `ComptAdminViewSet.claim` | `tagby-api-2.0/tagby_api/views/admin/compt.py` |
| `GET /manage/dm-group/target-list` | `DmGroupAdminViewSet.get_target_list` | `tagby-api-2.0/tagby_api/views/admin/dm_group.py` |
| `GET /manage/expg-re/input-option-meta` | `ExpgReAdminViewSet.get_input_option_meta` | `tagby-api-2.0/tagby_api/views/admin/expg_re.py` |
| `GET /manage/expg/` | `ExpgAdminViewSet.list` | `tagby-api-2.0/tagby_api/views/admin/expg.py` |
| `GET /manage/influencer/caution-count` | `InfluencerAdminViewSet.get_caution_count` | `tagby-api-2.0/tagby_api/views/admin/influencer.py` |
| `GET /manage/influencer/claim-list` | `InfluencerAdminViewSet.get_claim_list` | `tagby-api-2.0/tagby_api/views/admin/influencer.py` |
| `GET /manage/influencer/score-evaluates` | `InfluencerAdminViewSet.get_score_evalutes` | `tagby-api-2.0/tagby_api/views/admin/influencer.py` |
| `GET /manage/influencer/score-log-list` | `InfluencerAdminViewSet.get_score_log_list` | `tagby-api-2.0/tagby_api/views/admin/influencer.py` |
| `GET /manage/influencer/search` | `InfluencerAdminViewSet.get_inf_list` | `tagby-api-2.0/tagby_api/views/admin/influencer.py` |
| `GET /manage/member/inf` | `MemberAdminViewset.get_inf_list` | `tagby-api-2.0/tagby_api/views/admin/member.py` |
| `GET /manage/member/vendor` | `MemberAdminViewset.get_vendor_list` | `tagby-api-2.0/tagby_api/views/admin/member.py` |
| `GET /manage/notice/get` | `NoticeInfoAdminViewSet.get_admin_notice` | `tagby-api-2.0/tagby_api/views/admin/notice.py` |
| `GET /manage/notice/list` | `NoticeInfoAdminViewSet.list_admin_notice` | `tagby-api-2.0/tagby_api/views/admin/notice.py` |
| `GET /manage/order-group/timeline-list` | `OrderGroupAdminViewSet.get_timeline_list` | `tagby-api-2.0/tagby_api/views/admin/order_group.py` |
| `GET /manage/pay/adv/charge-list` | `PayAdminViewSet.adv_charge_list` | `tagby-api-2.0/tagby_api/views/admin/pay.py` |
| `GET /manage/resolution/list` | `ResolutionAdminViewset.manage` | `tagby-api-2.0/tagby_api/views/admin/resolution.py` |
| `GET /manage/resolution/no-confirmed-resolutions` | `ResolutionAdminViewset.get_no_confirmed_resolutions` | `tagby-api-2.0/tagby_api/views/admin/resolution.py` |
| `GET /manage/sns/detail` | `SnsAdminViewSet.sns_detail` | `tagby-api-2.0/tagby_api/views/admin/sns.py` |
| `GET /manage/sns/list` | `SnsAdminViewSet.sns_list` | `tagby-api-2.0/tagby_api/views/admin/sns.py` |
| `GET /myshop/check-url-path` | `MyshopInfoViewset.check_url_path` | `tagby-api-2.0/tagby_api/views/commerce/myshop.py` |
| `GET /myshop/info` | `MyshopInfoViewset.get_myshop_info` | `tagby-api-2.0/tagby_api/views/commerce/myshop.py` |
| `GET /myshop/is-delay` | `MyshopInfoViewset.get_myshop_is_delay` | `tagby-api-2.0/tagby_api/views/commerce/myshop.py` |
| `GET /myshop/order` | `MyshopInfoViewset.get_myshop_order` | `tagby-api-2.0/tagby_api/views/commerce/myshop.py` |
| `GET /myshop/product/v2/member` | `MyshopDisplayInfoViewset.get_myshop_display_list_by_shopper_v2` | `tagby-api-2.0/tagby_api/views/commerce/myshop.py` |
| `GET /myshop/profitable` | `MyshopInfoViewset.get_profitable_mystores` | `tagby-api-2.0/tagby_api/views/commerce/myshop.py` |
| `GET /myshop/recently-created` | `MyshopInfoViewset.get_recently_created_mystores` | `tagby-api-2.0/tagby_api/views/commerce/myshop.py` |
| `GET /myshop/statistics` | `MyshopInfoViewset.get_myshop_statistics` | `tagby-api-2.0/tagby_api/views/commerce/myshop.py` |
| `GET /notice/get/inf` | `NoticeInfoViewSet.get_inf_notice` | `tagby-api-2.0/tagby_api/views/notice/notice.py` |
| `GET /notice/list/inf` | `NoticeInfoViewSet.list_inf_notice` | `tagby-api-2.0/tagby_api/views/notice/notice.py` |
| `GET /order/detail/inf` | `OrderInfoViewset.get_order_detail_by_inf, OrderInfoViewset.get_order_detail_influencer` | `tagby-api-2.0/tagby_api/views/commerce/order.py` |
| `GET /order/shp` | `OrderInfoViewset.shopper_order` | `tagby-api-2.0/tagby_api/views/commerce/order.py` |
| `GET /payment/pay/list/biz` | `PayInfoViewSet.get_payment_list_adv` | `tagby-api-2.0/tagby_api/views/payment/payment.py` |
| `GET /point/adm/list` | `PointInfoViewSet.get_point_list_adm` | `tagby-api-2.0/tagby_api/views/point/point.py` |
| `GET /point_exchange/adm/list` | `PointExchangeInfoViewSet.get_point_exchange_list_adm` | `tagby-api-2.0/tagby_api/views/point/point.py` |
| `GET /posting-confirm/` | `PostingURLInfoViewSet.list` | `tagby-api-2.0/tagby_api/views/campaign/campaign_manage.py` |
| `GET /posting-confirm/comments/biz` | `PostingURLInfoViewSet.get_posting_comment_list_adv` | `tagby-api-2.0/tagby_api/views/campaign/campaign_manage.py` |
| `GET /posting-confirm/comments/share` | `PostingURLInfoViewSet.get_posting_comment_list_share` | `tagby-api-2.0/tagby_api/views/campaign/campaign_manage.py` |
| `GET /posting-confirm/compt-campaign/inf/manage` | `PostingURLInfoViewSet.get_compt_campaign_inf_mission_info` | `tagby-api-2.0/tagby_api/views/campaign/campaign_manage.py` |
| `GET /posting-confirm/v2/expg/list` | `PostingURLInfoViewSet.get_expg_campaign_posting_sns_list_v2` | `tagby-api-2.0/tagby_api/views/campaign/campaign_manage.py` |
| `GET /posting-confirm/{pk}` | `PostingURLInfoViewSet.retrieve` | `tagby-api-2.0/tagby_api/views/campaign/campaign_manage.py` |
| `GET /pre-posting/inf/manage` | `PrePostingInfoViewSet.get_pre_posting_info` | `tagby-api-2.0/tagby_api/views/campaign/campaign_manage.py` |
| `GET /pre-posting/list` | `PrePostingInfoViewSet.get_list` | `tagby-api-2.0/tagby_api/views/campaign/campaign_manage.py` |
| `GET /pre-posting/{pk}` | `PrePostingInfoViewSet.retrieve` | `tagby-api-2.0/tagby_api/views/campaign/campaign_manage.py` |
| `GET /product/list/specific-selling` | `ProductInfoViewset.get_specific_selling_product_list` | `tagby-api-2.0/tagby_api/views/commerce/product.py` |
| `GET /product/v2/detail/inf` | `ProductInfoViewset.get_product_detail_by_inf_v2` | `tagby-api-2.0/tagby_api/views/commerce/product.py` |
| `GET /product/v2/detail/shp` | `ProductInfoViewset.get_product_detail_by_shopper_v2` | `tagby-api-2.0/tagby_api/views/commerce/product.py` |
| `GET /resolution/claim-detail-request/{pk}/detail` | `ClaimDetailRequestViewset.get_detail` | `tagby-api-2.0/tagby_api/views/resolution/detail_request.py` |
| `GET /resolution/claim/claimable-campaign-list` | `ClaimInfoViewset.get_claimable_campaign_list` | `tagby-api-2.0/tagby_api/views/resolution/claim.py` |
| `GET /resolution/claim/list/biz` | `ClaimInfoViewset.get_list_by_adv` | `tagby-api-2.0/tagby_api/views/resolution/claim.py` |
| `GET /resolution/claim/{pk}/detail/biz` | `ClaimInfoViewset.get_detail_by_adv` | `tagby-api-2.0/tagby_api/views/resolution/claim.py` |
| `GET /resolution/claim/{pk}/objection` | `ClaimInfoViewset.get_objection` | `tagby-api-2.0/tagby_api/views/resolution/claim.py` |
| `GET /resolution/claim/{pk}/reprocessing` | `ClaimInfoViewset.get_reprocessing` | `tagby-api-2.0/tagby_api/views/resolution/claim.py` |
| `GET /resolution/{pk}/detail` | `ResolutionInfoViewset.get_detail` | `tagby-api-2.0/tagby_api/views/resolution/resolution.py` |
| `GET /sample/auth` | `SampleViewSet.sample_auth` | `tagby-api-2.0/tagby_api/views/sample.py` |
| `GET /sample/instagram/me` | `SampleViewSet.instagram_follow_auth_me` | `tagby-api-2.0/tagby_api/views/sample.py` |
| `GET /sample/instagram/pool` | `SampleViewSet.instagram_pool_manager` | `tagby-api-2.0/tagby_api/views/sample.py` |
| `GET /sample/instagram/pool/include` | `SampleViewSet.instagram_pool_include` | `tagby-api-2.0/tagby_api/views/sample.py` |
| `GET /sample/instagram/pool/inf` | `SampleViewSet.instagram_pool_manager_inf` | `tagby-api-2.0/tagby_api/views/sample.py` |
| `GET /sample/posting/capture` | `SampleViewSet.posting_capture` | `tagby-api-2.0/tagby_api/views/sample.py` |
| `GET /sample/test` | `SampleViewSet.sample_test` | `tagby-api-2.0/tagby_api/views/sample.py` |
| `GET /sample/validate/test` | `SampleViewSet.validate_test_get` | `tagby-api-2.0/tagby_api/views/sample.py` |
| `GET /sns/statistics` | `SNSInfoViewSet.get_statistics_data` | `tagby-api-2.0/tagby_api/views/sns/sns.py` |
| `GET /sns_register/auth` | `SNSRegisterViewSet.get_auth_redirect` | `tagby-api-2.0/tagby_api/views/sns/sns_registration.py` |
| `GET /subscription-product/biz` | `SubscriptionProductInfoViewSet.get_subscription_product_info_adv` | `tagby-api-2.0/tagby_api/views/subscription/subscription.py` |
| `GET /vendor/additional-info/detail` | `VendorInfoViewset.get_addtional_vendor_info` | `tagby-api-2.0/tagby_api/views/commerce/vendor.py` |
| `GET /vendor/business/detail` | `VendorInfoViewset.get_business_info` | `tagby-api-2.0/tagby_api/views/commerce/vendor.py` |
| `PATCH /manage/notice/update` | `NoticeInfoAdminViewSet.update_admin_notice` | `tagby-api-2.0/tagby_api/views/admin/notice.py` |
| `PATCH /vendor/update` | `VendorInfoViewset.update_detail` | `tagby-api-2.0/tagby_api/views/commerce/vendor.py` |
| `PATCH /vendor/update-business` | `VendorInfoViewset.update_business_detail` | `tagby-api-2.0/tagby_api/views/commerce/vendor.py` |
| `POST /auth/login/flw` | `AuthViewSet.login_flw` | `tagby-api-2.0/tagby_api/views/auth.py` |
| `POST /banner/` | `BannerInfoViewSet.create` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `POST /biz/join` | `AdvertiserInfoViewSet.join` | `tagby-api-2.0/tagby_api/views/advertiser.py` |
| `POST /biz/join/resend` | `AdvertiserInfoViewSet.join_resend` | `tagby-api-2.0/tagby_api/views/advertiser.py` |
| `POST /biz/join/verify` | `AdvertiserInfoViewSet.join_verify` | `tagby-api-2.0/tagby_api/views/advertiser.py` |
| `POST /biz/phone/auth` | `AdvertiserInfoViewSet.adv_phone_auth` | `tagby-api-2.0/tagby_api/views/advertiser.py` |
| `POST /biz/phone/verify` | `AdvertiserInfoViewSet.adv_phone_verify` | `tagby-api-2.0/tagby_api/views/advertiser.py` |
| `POST /campaign-item/v2/register` | `CampaignItemViewSetV2.create_item` | `tagby-api-2.0/tagby_api/views/campaign/new_campaign_register.py` |
| `POST /campaign-question/v2/register` | `CampaignQuestionViewSetV2.create_question` | `tagby-api-2.0/tagby_api/views/campaign/new_campaign_register.py` |
| `POST /campaign-suggest/biz/list` | `CampaignSuggestionViewSet.get_suggestion_list_adv` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `POST /campaign-suggest/possible-list` | `CampaignSuggestionViewSet.get_possible_sns_list` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `POST /campaign/biz-selected-inf-list` | `CampaignViewSet.get_selected_inf_list` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `POST /campaign/copy` | `CampaignViewSet.copy_campaign` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `POST /campaign/expg/register` | `CampaignViewSet.expg_campaign_register_done` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `POST /campaign/register` | `CampaignViewSet.campaign_register_done` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `POST /cart/list/shp` | `CartInfoViewset.get_cart_list_shp` | `tagby-api-2.0/tagby_api/views/commerce/cart.py` |
| `POST /commerce/auth/order/shp` | `CommerceAuthViewSet.verify_order_and_issue_token` | `tagby-api-2.0/tagby_api/views/commerce/auth.py` |
| `POST /delivery/check-shipment/inf` | `DeliveryInfoViewset.check_shipment_by_inf` | `tagby-api-2.0/tagby_api/views/commerce/delivery.py` |
| `POST /delivery/register-tracking-no` | `DeliveryInfoViewset.register_tracking_no` | `tagby-api-2.0/tagby_api/views/commerce/delivery.py` |
| `POST /delivery/to-package` | `DeliveryInfoViewset.add_product_to_package` | `tagby-api-2.0/tagby_api/views/commerce/delivery.py` |
| `POST /delivery/update-tracking-no` | `DeliveryInfoViewset.update_tracking_no` | `tagby-api-2.0/tagby_api/views/commerce/delivery.py` |
| `POST /exp-product/{pk}/auto-save` | `ExpProductInfoViewSet.exp_product_auto_save` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `POST /exp-product/{pk}/offline-place` | `ExpProductInfoViewSet.register_offline_place` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `POST /exp-product/{pk}/offline-place/delete` | `ExpProductInfoViewSet.delete_offline_place` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `POST /exp-product/{pk}/online-coupon` | `ExpProductInfoViewSet.register_online_coupon` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `POST /exp-product/{pk}/online-coupon/upload` | `ExpProductInfoViewSet.register_online_coupon_using_file` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `POST /exp-product/{pk}/option` | `ExpProductInfoViewSet.set_exp_product_option` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `POST /exp-product/{pk}/option/delete` | `ExpProductInfoViewSet.del_exp_product_option` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `POST /exp-product/{pk}/option/detail` | `ExpProductInfoViewSet.set_exp_product_option_detail` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `POST /exp-product/{pk}/option/detail/delete` | `ExpProductInfoViewSet.del_exp_product_option_detail` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `POST /exp-product/{pk}/quantity/update` | `ExpProductInfoViewSet.exp_product_quantity_update` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `POST /exp-shipment-place/` | `ExpShipmentPlaceViewSet.create` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `POST /exp-shipment-place/{pk}/delete` | `ExpShipmentPlaceViewSet.delete_place` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `POST /exp-shipment-place/{pk}/update` | `ExpShipmentPlaceViewSet.update_place` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `POST /expg-order/cancel/micro` | `ExpOrderInfoViewSet.cancel_exp_order_micro_service` | `tagby-api-2.0/tagby_api/views/campaign/exp_campaign_manage.py` |
| `POST /expg-order/download` | `ExpOrderInfoViewSet.download_order_list` | `tagby-api-2.0/tagby_api/views/campaign/exp_campaign_manage.py` |
| `POST /expg-order/inf/pay` | `ExpOrderInfoViewSet.inf_pay_order` | `tagby-api-2.0/tagby_api/views/campaign/exp_campaign_manage.py` |
| `POST /expg-order/inf/pay/v2` | `ExpOrderInfoViewSet.inf_pay_order_v2` | `tagby-api-2.0/tagby_api/views/campaign/exp_campaign_manage.py` |
| `POST /expg-order/upload` | `ExpOrderInfoViewSet.upload_order_list` | `tagby-api-2.0/tagby_api/views/campaign/exp_campaign_manage.py` |
| `POST /expg/posting/skip-all` | `ExpgManageViewSet.skip_all` | `tagby-api-2.0/tagby_api/views/campaign/exp_campaign_manage.py` |
| `POST /flw/auth/sms` | `FollowerInfoViewSet.auth_sms` | `tagby-api-2.0/tagby_api/views/follower.py` |
| `POST /flw/join` | `FollowerInfoViewSet.join` | `tagby-api-2.0/tagby_api/views/follower.py` |
| `POST /flw/login` | `FollowerInfoViewSet.login` | `tagby-api-2.0/tagby_api/views/follower.py` |
| `POST /influencer/filebox/code/certify` | `InfluencerInfoViewSet.filebox_code_certify` | `tagby-api-2.0/tagby_api/views/influencer.py` |
| `POST /influencer/filebox/code/verify` | `InfluencerInfoViewSet.filebox_code_verify` | `tagby-api-2.0/tagby_api/views/influencer.py` |
| `POST /influencer/point/migration` | `InfluencerInfoViewSet.point_migration` | `tagby-api-2.0/tagby_api/views/influencer.py` |
| `POST /instagram/follow-auth/auth/code/verify/inf` | `FollowAuthInfAuthView.code_verify` | `tagby-api-2.0/tagby_api/views/sns/instagram/follow_auth.py` |
| `POST /instagramweb/crawl_post` | `XInstagramWebCrawlViewSet.crawl_post` | `tagby-api-2.0/tagby_api/views/sns/instagram_web_crawl.py` |
| `POST /instagramweb/get_hashtag_feed` | `XInstagramWebCrawlViewSet.get_hashtag_feed` | `tagby-api-2.0/tagby_api/views/sns/instagram_web_crawl.py` |
| `POST /instagramweb/get_media_likers` | `XInstagramWebCrawlViewSet.get_media_likers` | `tagby-api-2.0/tagby_api/views/sns/instagram_web_crawl.py` |
| `POST /instagramweb/get_post_comments` | `XInstagramWebCrawlViewSet.get_post_comments` | `tagby-api-2.0/tagby_api/views/sns/instagram_web_crawl.py` |
| `POST /instagramweb/get_user_followers` | `XInstagramWebCrawlViewSet.get_user_followers` | `tagby-api-2.0/tagby_api/views/sns/instagram_web_crawl.py` |
| `POST /instagramweb/get_user_followings` | `XInstagramWebCrawlViewSet.get_user_followings` | `tagby-api-2.0/tagby_api/views/sns/instagram_web_crawl.py` |
| `POST /instagramweb/save_post` | `XInstagramWebCrawlViewSet.save_post` | `tagby-api-2.0/tagby_api/views/sns/instagram_web_crawl.py` |
| `POST /manage/advertiser/refund-subs` | `AdvertiserAdminViewSet.refund_subs` | `tagby-api-2.0/tagby_api/views/admin/advertiser.py` |
| `POST /manage/advertiser/revert` | `AdvertiserAdminViewSet.revert_adv` | `tagby-api-2.0/tagby_api/views/admin/advertiser.py` |
| `POST /manage/app-push/get-inf-idx-list` | `AppPushAdminViewSet.get_inf_idx_list` | `tagby-api-2.0/tagby_api/views/admin/app_push.py` |
| `POST /manage/commerce/order` | `CommerceAdminViewset.get_order_list` | `tagby-api-2.0/tagby_api/views/admin/commerce.py` |
| `POST /manage/commerce/order/cancel` | `CommerceAdminViewset.order_cancel_adm` | `tagby-api-2.0/tagby_api/views/admin/commerce.py` |
| `POST /manage/commerce/order/cancel-calculate` | `CommerceAdminViewset.calculate_cancel_price_shopper` | `tagby-api-2.0/tagby_api/views/admin/commerce.py` |
| `POST /manage/commerce/order/excel` | `CommerceAdminViewset.get_order_excel` | `tagby-api-2.0/tagby_api/views/admin/commerce.py` |
| `POST /manage/compt-re/extend-chat-expiration` | `ComptReAdminViewSet.extend_chat_expiration` | `tagby-api-2.0/tagby_api/views/admin/compt_re.py` |
| `POST /manage/compt-re/register-posting` | `ComptReAdminViewSet.register_posting` | `tagby-api-2.0/tagby_api/views/admin/compt_re.py` |
| `POST /manage/compt/update-endless-mission` | `ComptAdminViewSet.update_endless_mission` | `tagby-api-2.0/tagby_api/views/admin/compt.py` |
| `POST /manage/compt/update-mission` | `ComptAdminViewSet.update_mission` | `tagby-api-2.0/tagby_api/views/admin/compt.py` |
| `POST /manage/dm-group/add-target-list` | `DmGroupAdminViewSet.add_target_list` | `tagby-api-2.0/tagby_api/views/admin/dm_group.py` |
| `POST /manage/dm-group/create-group` | `DmGroupAdminViewSet.create_group` | `tagby-api-2.0/tagby_api/views/admin/dm_group.py` |
| `POST /manage/dm-group/delete-target` | `DmGroupAdminViewSet.delete_target` | `tagby-api-2.0/tagby_api/views/admin/dm_group.py` |
| `POST /manage/dm-group/search-list` | `DmGroupAdminViewSet.search_list` | `tagby-api-2.0/tagby_api/views/admin/dm_group.py` |
| `POST /manage/dm-group/update-group` | `DmGroupAdminViewSet.update_group` | `tagby-api-2.0/tagby_api/views/admin/dm_group.py` |
| `POST /manage/dm-group/update-target` | `DmGroupAdminViewSet.update_target` | `tagby-api-2.0/tagby_api/views/admin/dm_group.py` |
| `POST /manage/dm-result/search-list` | `DmResultAdminViewSet.search_list` | `tagby-api-2.0/tagby_api/views/admin/dm_result.py` |
| `POST /manage/inf-recommend/set-missing-seed` | `InfRecommendAdminViewSet.set_missing_seed` | `tagby-api-2.0/tagby_api/views/admin/inf_recommend.py` |
| `POST /manage/influencer/ban` | `InfluencerAdminViewSet.ban` | `tagby-api-2.0/tagby_api/views/admin/influencer.py` |
| `POST /manage/influencer/release-ban` | `InfluencerAdminViewSet.release_ban` | `tagby-api-2.0/tagby_api/views/admin/influencer.py` |
| `POST /manage/influencer/update-caution-state-to-addition` | `InfluencerAdminViewSet.update_caution_state_to_addition` | `tagby-api-2.0/tagby_api/views/admin/influencer.py` |
| `POST /manage/influencer/update-caution-state-to-cancel` | `InfluencerAdminViewSet.update_caution_state_to_cancel` | `tagby-api-2.0/tagby_api/views/admin/influencer.py` |
| `POST /manage/influencer/update-score` | `InfluencerAdminViewSet.update_score` | `tagby-api-2.0/tagby_api/views/admin/influencer.py` |
| `POST /manage/labeling/search-result-list` | `LabelingAdminViewSet.search_labeling_result_list` | `tagby-api-2.0/tagby_api/views/admin/labeling.py` |
| `POST /manage/message-group/test-app-push` | `MessageGroupAdminViewSet.test_app_push` | `tagby-api-2.0/tagby_api/views/admin/message_group.py` |
| `POST /manage/notice/create` | `NoticeInfoAdminViewSet.create_admin_notice` | `tagby-api-2.0/tagby_api/views/admin/notice.py` |
| `POST /manage/order/excel` | `OrderAdminViewSet.order_excel` | `tagby-api-2.0/tagby_api/views/admin/order.py` |
| `POST /manage/point-point/excel` | `PointPointAdminViewSet.excel_point` | `tagby-api-2.0/tagby_api/views/admin/point_point.py` |
| `POST /manage/point/approval` | `PointAdminViewset.adm_approval_exchange_point` | `tagby-api-2.0/tagby_api/views/admin/point.py` |
| `POST /manage/point/cancel` | `PointAdminViewset.adm_cancel_exchange_point` | `tagby-api-2.0/tagby_api/views/admin/point.py` |
| `POST /manage/point/excel` | `PointAdminViewset.admin_point_excel_download` | `tagby-api-2.0/tagby_api/views/admin/point.py` |
| `POST /manage/point/list` | `PointAdminViewset.admin_point_list` | `tagby-api-2.0/tagby_api/views/admin/point.py` |
| `POST /manage/resolution/unlock-point` | `ResolutionAdminViewset.unlock_point` | `tagby-api-2.0/tagby_api/views/admin/resolution.py` |
| `POST /manage/resolution/update` | `ResolutionAdminViewset.update_resolution` | `tagby-api-2.0/tagby_api/views/admin/resolution.py` |
| `POST /manage/resolution/update-claim-step` | `ResolutionAdminViewset.update_step` | `tagby-api-2.0/tagby_api/views/admin/resolution.py` |
| `POST /manage/sns/match-id-list` | `SnsAdminViewSet.match_id_list` | `tagby-api-2.0/tagby_api/views/admin/sns.py` |
| `POST /manage/sns/register-blind-sns` | `SnsAdminViewSet.register_blind_sns` | `tagby-api-2.0/tagby_api/views/admin/sns.py` |
| `POST /manage/sns/web-auth/ticket` | `SnsAdminViewSet.sns_web_auth_ticket` | `tagby-api-2.0/tagby_api/views/admin/sns.py` |
| `POST /order/account-pay-change/micro` | `OrderInfoViewset.change_account_order_paid_micro` | `tagby-api-2.0/tagby_api/views/commerce/order.py` |
| `POST /order/cancel-calculate/inf` | `OrderInfoViewset.calculate_cancel_price_influencer` | `tagby-api-2.0/tagby_api/views/commerce/order.py` |
| `POST /order/cancel/micro` | `OrderInfoViewset.cancel_order_micro_service` | `tagby-api-2.0/tagby_api/views/commerce/order.py` |
| `POST /order/change-state` | `OrderInfoViewset.change_order_state` | `tagby-api-2.0/tagby_api/views/commerce/order.py` |
| `POST /order/detail/vendor` | `OrderInfoViewset.get_order_detail_by_vendor` | `tagby-api-2.0/tagby_api/views/commerce/order.py` |
| `POST /order/list/shp` | `OrderInfoViewset.get_order_list_by_shopper` | `tagby-api-2.0/tagby_api/views/commerce/order.py` |
| `POST /order/pay/shp` | `OrderInfoViewset.pay_order_shopper` | `tagby-api-2.0/tagby_api/views/commerce/order.py` |
| `POST /order/to-unavailable` | `OrderInfoViewset.change_to_unavailable` | `tagby-api-2.0/tagby_api/views/commerce/order.py` |
| `POST /payment/pay/re-pay/biz` | `PayInfoViewSet.get_re_payment_adv` | `tagby-api-2.0/tagby_api/views/payment/payment.py` |
| `POST /point/adm` | `PointInfoViewSet.create_point_adm` | `tagby-api-2.0/tagby_api/views/point/point.py` |
| `POST /point/{pk}/adm/delete` | `PointInfoViewSet.delete_point_adm` | `tagby-api-2.0/tagby_api/views/point/point.py` |
| `POST /point_exchange/{pk}/adm/approval` | `PointExchangeInfoViewSet.approval_exchange_point_adm` | `tagby-api-2.0/tagby_api/views/point/point.py` |
| `POST /posting-confirm/user/confirm` | `PostingURLInfoViewSet.confirm_posting` | `tagby-api-2.0/tagby_api/views/campaign/campaign_manage.py` |
| `POST /posting-confirm/user/skip-all` | `PostingURLInfoViewSet.skip_all` | `tagby-api-2.0/tagby_api/views/campaign/campaign_manage.py` |
| `POST /posting-confirm/v2/user/confirm` | `PostingURLInfoViewSet.confirm_posting_v2` | `tagby-api-2.0/tagby_api/views/campaign/campaign_manage.py` |
| `POST /posting-confirm/v2/user/skip` | `PostingURLInfoViewSet.skip_posting_v2` | `tagby-api-2.0/tagby_api/views/campaign/campaign_manage.py` |
| `POST /posting-confirm/{pk}/url/register` | `PostingURLInfoViewSet.inf_url_update_legacy` | `tagby-api-2.0/tagby_api/views/campaign/campaign_manage.py` |
| `POST /pre-posting/blog/create` | `PrePostingInfoViewSet.create_pre_posting_blog_campaign` | `tagby-api-2.0/tagby_api/views/campaign/campaign_manage.py` |
| `POST /product/add-options` | `ProductInfoViewset.add_options` | `tagby-api-2.0/tagby_api/views/commerce/product.py` |
| `POST /product/delete-all-options` | `ProductInfoViewset.delete_all_options` | `tagby-api-2.0/tagby_api/views/commerce/product.py` |
| `POST /product/list/popular` | `ProductInfoViewset.get_popular_product_list` | `tagby-api-2.0/tagby_api/views/commerce/product.py` |
| `POST /promotion/codes/apply` | `CodeViewSet.apply_code` | `tagby-api-2.0/tagby_api/views/promotion/code.py` |
| `POST /pushMessage/influencer_list` | `PushMessageViewSet.influencer_list` | `tagby-api-2.0/tagby_api/views/push_message.py` |
| `POST /resolution/claim/check-ongoing-claim/biz` | `ClaimInfoViewset.check_ongoing_claim_adv` | `tagby-api-2.0/tagby_api/views/resolution/claim.py` |
| `POST /resolution/claim/check-ongoing-claim/inf` | `ClaimInfoViewset.check_ongoing_claim_inf` | `tagby-api-2.0/tagby_api/views/resolution/claim.py` |
| `POST /resolution/claim/claimable-inf-list` | `ClaimInfoViewset.get_claimable_inf_list` | `tagby-api-2.0/tagby_api/views/resolution/claim.py` |
| `POST /resolution/claim/{pk}/confirm-action` | `ClaimInfoViewset.confirm_action` | `tagby-api-2.0/tagby_api/views/resolution/claim.py` |
| `POST /resolution/claim/{pk}/reject-action` | `ClaimInfoViewset.reject_action` | `tagby-api-2.0/tagby_api/views/resolution/claim.py` |
| `POST /resolution/{pk}/accept-action` | `ResolutionInfoViewset.accept_action` | `tagby-api-2.0/tagby_api/views/resolution/resolution.py` |
| `POST /resolution/{pk}/reject-action` | `ResolutionInfoViewset.reject_action` | `tagby-api-2.0/tagby_api/views/resolution/resolution.py` |
| `POST /sample/instagram/follow` | `SampleViewSet.instagram_follow_auth_manager` | `tagby-api-2.0/tagby_api/views/sample.py` |
| `POST /sample/instagram/follow/inf` | `SampleViewSet.instagram_follow_auth_manager_inf` | `tagby-api-2.0/tagby_api/views/sample.py` |
| `POST /sns-message/producer` | `SnsMessageViewSet.produce_message` | `tagby-api-2.0/tagby_api/views/sns_message.py` |
| `POST /sns/facebook/get_page` | `SNSInfoViewSet.get_facebook_pages` | `tagby-api-2.0/tagby_api/views/sns/sns.py` |
| `POST /sns/statistics/posting-images` | `SNSInfoViewSet.get_statistics_posting_images` | `tagby-api-2.0/tagby_api/views/sns/sns.py` |
| `POST /subscription/daily-pay-subscription/adv` | `SubscriptionInfoViewSet.daily_pay_subscription_adv` | `tagby-api-2.0/tagby_api/views/subscription/subscription.py` |
| `POST /takeback/change-state` | `TakebackInfoViewset.change_takeback_state` | `tagby-api-2.0/tagby_api/views/commerce/takeback.py` |
| `POST /takeback/detail/inf` | `TakebackInfoViewset.get_takeback_detail_by_shopper` | `tagby-api-2.0/tagby_api/views/commerce/takeback.py` |
| `POST /takeback/detail/shp` | `TakebackInfoViewset.get_takeback_detail_by_shopper` | `tagby-api-2.0/tagby_api/views/commerce/takeback.py` |
| `POST /takeback/detail/vendor` | `TakebackInfoViewset.get_takeback_detail_by_vendor` | `tagby-api-2.0/tagby_api/views/commerce/takeback.py` |
| `POST /takeback/list/vendor` | `TakebackInfoViewset.get_takeback_list_by_vendor` | `tagby-api-2.0/tagby_api/views/commerce/takeback.py` |
| `POST /takeback/shp` | `TakebackInfoViewset.shopper_takeback` | `tagby-api-2.0/tagby_api/views/commerce/takeback.py` |
| `POST /tracking/check/biz` | `ShortenURLInfoViewSet.check_link_info_adv` | `tagby-api-2.0/tagby_api/views/shorten_url/shorten_url.py` |
| `POST /tracking/enter/biz` | `ShortenURLInfoViewSet.enter_link_info_adv` | `tagby-api-2.0/tagby_api/views/shorten_url/shorten_url.py` |
| `POST /tracking/set/biz` | `ShortenURLInfoViewSet.set_link_info_adv` | `tagby-api-2.0/tagby_api/views/shorten_url/shorten_url.py` |
| `PUT /banner/{pk}` | `BannerInfoViewSet.update` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `PUT /campaign-item/v2/delete` | `CampaignItemViewSetV2.delete_item` | `tagby-api-2.0/tagby_api/views/campaign/new_campaign_register.py` |
| `PUT /campaign-question/update` | `CampaignQuestionViewSet.update_question` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `PUT /campaign-question/v2/delete` | `CampaignQuestionViewSetV2.delete_question` | `tagby-api-2.0/tagby_api/views/campaign/new_campaign_register.py` |
| `PUT /campaign-question/v2/update` | `CampaignQuestionViewSetV2.update_question` | `tagby-api-2.0/tagby_api/views/campaign/new_campaign_register.py` |
| `PUT /campaign/v2/{pk}/partial-update` | `CampaignViewSetV2.update_compt_campaign` | `tagby-api-2.0/tagby_api/views/campaign/new_campaign_register.py` |
| `PUT /exp-product/{pk}/option/quantity/update` | `ExpProductInfoViewSet.set_exp_product_option_quantity` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `PUT /expg-order/biz/coupon/update` | `ExpOrderInfoViewSet.update_coupon_for_advertiser` | `tagby-api-2.0/tagby_api/views/campaign/exp_campaign_manage.py` |
| `PUT /expg-order/inf/coupon/use` | `ExpOrderInfoViewSet.check_using_coupon_for_influencer` | `tagby-api-2.0/tagby_api/views/campaign/exp_campaign_manage.py` |
| `PUT /expg-order/{pk}/cancel` | `ExpOrderInfoViewSet.cancel_order_for_adv` | `tagby-api-2.0/tagby_api/views/campaign/exp_campaign_manage.py` |
| `PUT /expg-order/{pk}/ready` | `ExpOrderInfoViewSet.update_order_ready` | `tagby-api-2.0/tagby_api/views/campaign/exp_campaign_manage.py` |
| `PUT /expg-order/{pk}/tracking` | `ExpOrderInfoViewSet.update_order_tracking` | `tagby-api-2.0/tagby_api/views/campaign/exp_campaign_manage.py` |
| `PUT /pre-posting/{pk}/skip-one` | `PrePostingInfoViewSet.skip_one` | `tagby-api-2.0/tagby_api/views/campaign/campaign_manage.py` |
| `PUT /recommend/{pk}` | `RecommendationCampaignInfoViewSet.update` | `tagby-api-2.0/tagby_api/views/campaign/campaign.py` |
| `PUT /sns/{pk}/micro/update` | `SNSInfoViewSet.update_sns_info_micro` | `tagby-api-2.0/tagby_api/views/sns/sns.py` |
