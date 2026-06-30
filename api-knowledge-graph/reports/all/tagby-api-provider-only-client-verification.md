# tagby-api-2.0 Provider-Only Client Verification

> Superseded for unused-review decisions: this file checks endpoint strings in client code, but endpoint declaration alone is not active use. Use `api-knowledge-graph/reports/all/tagby-api-provider-only-route-verification.md` for the front-route based review.

Source report: `api-knowledge-graph/reports/all/tagby-api-provider-only-review.md`

This review re-scans client-side repositories for literal endpoint usage and common dynamic path interpolation. It is only a client-code verification: it does not prove absence of external callers, server-to-server callers, webhooks, payment callbacks, cron jobs, or mobile WebView/deeplink entrypoints outside the scanned repositories.

## Scope

| Field | Value |
| --- | --- |
| APIs reviewed | `379` |
| Client roots scanned | `tagby-app-2.0, tagby-admin-front, tagby-frontend, tagby-commerce-2.0, tagby-app-landing-web, tagby-app-analytics` |
| Ignored as non-runtime evidence | `node_modules`, build/dist outputs, iOS framework artifacts, OpenAPI/type declaration files |
| Matching rules | exact endpoint with path boundaries; `{...}`/`<...>` dynamic segments matched against JS/Dart interpolation such as `${id}` and `$id` |

## Summary

| Verdict | Count | Meaning |
| --- | ---: | --- |
| `confirmed-client-use` | `82` | Runtime client source contains API-call or API-endpoint evidence. Not safe to treat as unused from client repos. |
| `no-client-evidence` | `293` | No matching client-side endpoint evidence found in scanned repos. Client-side unused candidate only. |
| `example-only` | `3` | Only example/demo screen code contains the endpoint. Review before cleanup. |
| `weak-url-hit-review` | `1` | URL-like hit exists, but context is not an API call. Manual review result is noted below. |

### Confirmed Client Use By Repo

| Repo | API count |
| --- | ---: |
| `tagby-admin-front` | `2` |
| `tagby-app-2.0` | `49` |
| `tagby-commerce-2.0` | `2` |
| `tagby-frontend` | `30` |

## Confirmed Client Use

These APIs appear in runtime client source/API constants and should not be considered unused from client repos without deeper migration analysis.

| API | Evidence |
| --- | --- |
| `ANY /campaign-apply/select-inf/temp/` | `tagby-frontend/apps/tagby/src/api/campaign/manage/select.ts:285` `/campaign-apply/select-inf/temp/` |
| `ANY /campaign/inf-evaluation/` | `tagby-frontend/apps/tagby/src/api/campaign/manage/posting.ts:124` `/campaign/inf-evaluation/` |
| `ANY /check-ssn/inf/` | `tagby-app-2.0/lib/data/network/api_getters.dart:32` `/check-ssn/inf/` |
| `ANY /link/follow/code/issue/flw/` | `tagby-frontend/apps/link/apis/subscription/index.ts:47` `/link/follow/code/issue/flw/` |
| `ANY /link/follow/register/` | `tagby-frontend/apps/link/apis/subscription/index.ts:32` `/link/follow/register/` |
| `ANY /link/follow/register/code/issue/` | `tagby-frontend/apps/link/apis/subscription/index.ts:13` `/link/follow/register/code/issue/` |
| `ANY /link/follow/remove/` | `tagby-frontend/apps/link/apis/subscription/index.ts:82` `/link/follow/remove/` |
| `ANY /link/link/inf/` | `tagby-frontend/apps/link/apis/link/index.ts:236` `/link/link/inf/` |
| `ANY /link/link/move-seq/inf/` | `tagby-frontend/apps/link/apis/link/index.ts:331` `/link/link/move-seq/inf/` |
| `ANY /link/notice/inf/` | `tagby-frontend/apps/link/apis/notice/index.ts:43` `/link/notice/inf/` |
| `ANY /naverpay/pre-process/` | `tagby-app-2.0/lib/data/network/api_getters.dart:46` `/naverpay/pre-process/` |
| `ANY /nicepay/post-process/mobile/refactory/` | `tagby-commerce-2.0/src/components/Nicepay/NicepayForm.vue:86` `/nicepay/post-process/mobile/refactory/` |
| `ANY /notification/inf/list/` | `tagby-app-2.0/lib/data/global/app_state_provider.dart:89` `/notification/inf/list/` |
| `ANY /notification/inf/read/` | `tagby-app-2.0/lib/common/constant/constants.dart:250` `/notification/inf/read/`<br>`tagby-app-2.0/lib/data/network/end_point/end_point.dart:95` `/notification/inf/read/` |
| `ANY /notification/inf/short-message/list/` | `tagby-app-2.0/lib/common/constant/constants.dart:236` `/notification/inf/short-message/list/`<br>`tagby-app-2.0/lib/data/network/end_point/end_point.dart:96` `/notification/inf/short-message/list/` |
| `ANY /notification/inf/unread-count/` | `tagby-app-2.0/lib/data/global/app_state_provider.dart:73` `/notification/inf/unread-count/` |
| `GET /biz/business/detail` | `tagby-frontend/apps/tagby/src/api/account/account.ts:131` `/biz/business/detail/` |
| `GET /biz/caution/count` | `tagby-frontend/apps/tagby/src/api/account/penalty.ts:38` `/biz/caution/count/` |
| `GET /biz/devices` | `tagby-frontend/apps/tagby/src/api/account/device.ts:16` `/biz/devices/` |
| `GET /campaign-guide/` | `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Components/Guide/CommonGuideUpload.vue:218` `/campaign-guide/`<br>`tagby-frontend/apps/tagby/src/components/Campaign/Manage/Components/Guide/InfoTable.vue:484` `/campaign-guide/`<br>+1 more |
| `GET /campaign-item/{pk}` | `tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/Question/BasicItems/OfferItem.vue:284` `/campaign-item/${idx}/`<br>`tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/SimpleRecruit/Question/BasicItems/OfferItem.vue:136` `/campaign-item/${idx}/` |
| `GET /campaign-suggest/inf/list` | `tagby-app-2.0/lib/common/constant/constants.dart:302` `/campaign-suggest/inf/list`<br>`tagby-app-2.0/lib/common/constant/urls_const.dart:66` `/campaign-suggest/inf/list` |
| `GET /campaign/compt/list` | `tagby-app-2.0/lib/common/constant/constants.dart:229` `/campaign/compt/list/`<br>`tagby-app-2.0/lib/data/network/end_point/end_point.dart:66` `/campaign/compt/list/` |
| `GET /campaign/compt/recruit-list` | `tagby-app-2.0/lib/common/constant/constants.dart:235` `/campaign/compt/recruit-list/`<br>`tagby-app-2.0/lib/data/network/end_point/end_point.dart:69` `/campaign/compt/recruit-list/` |
| `GET /campaign/expg/list` | `tagby-app-2.0/lib/common/constant/constants.dart:230` `/campaign/expg/list/`<br>`tagby-app-2.0/lib/data/network/end_point/end_point.dart:63` `/campaign/expg/list/` |
| `GET /campaign/inf/my-campaign` | `tagby-app-2.0/lib/data/network/end_point/end_point.dart:64` `/campaign/inf/my-campaign` |
| `GET /campaign/statistics/naver-keywords-avg` | `tagby-frontend/apps/tagby/src/api/campaign/manage/statistics/keyword.ts:52` `/campaign/statistics/naver-keywords-avg/` |
| `GET /campaign/statistics/naver-keywords-detail` | `tagby-frontend/apps/tagby/src/api/campaign/manage/statistics/keyword.ts:81` `/campaign/statistics/naver-keywords-detail/` |
| `GET /campaign/statistics/naver-keywords-timeline` | `tagby-frontend/apps/tagby/src/api/campaign/manage/statistics/keyword.ts:20` `/campaign/statistics/naver-keywords-timeline/` |
| `GET /cart/inf` | `tagby-app-2.0/lib/features/main_tab/market/screen/legacy_market_detail_screen.dart:428` `/cart/inf/`<br>`tagby-app-2.0/lib/data/network/api_getters.dart:40` `/cart/inf/` |
| `GET /cash-receipt/inf` | `tagby-app-2.0/lib/data/network/api_getters.dart:45` `/cash-receipt/inf/` |
| `GET /inf-recommend/available` | `tagby-frontend/apps/tagby/src/api/influencer/recommend.ts:80` `/inf-recommend/available/` |
| `GET /inf-recommend/first-searched-at` | `tagby-frontend/apps/tagby/src/api/influencer/recommend.ts:93` `/inf-recommend/first-searched-at/` |
| `GET /inf-recommend/result-detail` | `tagby-frontend/apps/tagby/src/api/influencer/recommend.ts:121` `/inf-recommend/result-detail/` |
| `GET /inf-recommend/result-list` | `tagby-frontend/apps/tagby/src/api/influencer/recommend.ts:108` `/inf-recommend/result-list/` |
| `GET /influencer/agree-log` | `tagby-app-2.0/lib/data/network/api_getters.dart:22` `/influencer/agree-log/` |
| `GET /influencer/device-token/check` | `tagby-app-2.0/.dev_env:7` `/influencer/device-token/check/`<br>`tagby-app-2.0/.live_env:6` `/influencer/device-token/check/`<br>+4 more |
| `GET /influencer/get-login` | `tagby-app-2.0/lib/data/network/api_getters.dart:23` `/influencer/get-login/` |
| `GET /info/app-version` | `tagby-app-2.0/lib/common/constant/constants.dart:259` `/info/app-version`<br>`tagby-app-2.0/lib/data/network/end_point/end_point.dart:112` `/info/app-version` |
| `GET /manage/compt-re/apply-detail-excel` | `tagby-admin-front/src/store/tagby/comptRe.js:868` `/manage/compt-re/apply-detail-excel/` |
| `GET /myshop/product` | `tagby-app-2.0/lib/features/main_tab/my_page/my_store/my_store_selling_products_screen.dart:142` `/myshop/product/`<br>`tagby-app-2.0/lib/features/main_tab/my_page/widgets/mystore.dart:719` `/myshop/product/`<br>+3 more |
| `GET /naver-search/result-list` | `tagby-frontend/apps/tagby/src/api/instant/keyword-ranking/index.ts:95` `/naver-search/result-list/` |
| `GET /order/inf` | `tagby-app-2.0/lib/data/network/api_getters.dart:42` `/order/inf/` |
| `GET /point/inf/list` | `tagby-app-2.0/lib/data/network/api_getters.dart:34` `/point/inf/list/` |
| `GET /point_exchange/inf` | `tagby-app-2.0/lib/data/network/api_getters.dart:26` `/point_exchange/inf/` |
| `GET /posting-confirm/expg-campaign/inf/manage` | `tagby-app-2.0/lib/common/constant/urls_const.dart:78` `/posting-confirm/expg-campaign/inf/manage/` |
| `GET /recommend/list` | `tagby-app-2.0/lib/common/constant/constants.dart:227` `/recommend/list/`<br>`tagby-app-2.0/lib/data/network/end_point/end_point.dart:110` `/recommend/list/` |
| `GET /resolution/claim/list/inf` | `tagby-app-2.0/lib/common/constant/constants.dart:243` `/resolution/claim/list/inf/`<br>`tagby-app-2.0/lib/data/network/end_point/end_point.dart:100` `/resolution/claim/list/inf/` |
| `GET /resolution/claim/unseen-count` | `tagby-app-2.0/lib/common/constant/constants.dart:277` `/resolution/claim/unseen-count/`<br>`tagby-app-2.0/lib/data/network/end_point/end_point.dart:101` `/resolution/claim/unseen-count/` |
| `GET /resolution/claim/{pk}/detail/inf` | `tagby-app-2.0/lib/common/constant/constants.dart:253` `/resolution/claim/$resolutionIndex/detail/inf`<br>`tagby-app-2.0/lib/data/network/end_point/end_point.dart:105` `/resolution/claim/$resolutionIndex/detail/inf` |
| `GET /sns/info` | `tagby-app-2.0/lib/data/network/api_getters.dart:17` `/sns/info/` |
| `GET /sns/list` | `tagby-app-2.0/lib/common/constant/constants.dart:228` `/sns/list/`<br>`tagby-app-2.0/lib/data/network/api_getters.dart:16` `/sns/list/`<br>+1 more |
| `POST /auth/login/tester` | `tagby-app-2.0/lib/features/launch/sign_up/screen/input_phone_screen.dart:380` `/auth/login/tester/` |
| `POST /campaign-apply/select/temp` | `tagby-frontend/apps/tagby/src/api/campaign/manage/select.ts:286` `/campaign-apply/select/temp/` |
| `POST /campaign-item/` | `tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/Question/BasicItems/OfferItem.vue:223` `/campaign-item/`<br>`tagby-frontend/apps/tagby/src/components/Campaign/StepInfo/SimpleRecruit/Question/BasicItems/OfferItem.vue:124` `/campaign-item/` |
| `POST /campaign-order/` | `tagby-frontend/apps/tagby/src/components/Campaign/Manage/PurchaseReview/Delivery.vue:547` `/campaign-order/`<br>`tagby-frontend/apps/tagby/src/components/Campaign/Manage/Compt/Delivery.vue:547` `/campaign-order/`<br>+1 more |
| `POST /delivery-destination/` | `tagby-app-2.0/lib/common/constant/urls_const.dart:87` `/delivery-destination/`<br>`tagby-app-2.0/lib/data/network/api_getters.dart:28` `/delivery-destination/`<br>+1 more |
| `POST /delivery/change-address/inf` | `tagby-app-2.0/lib/common/constant/constants.dart:239` `/delivery/change-address/inf/`<br>`tagby-app-2.0/lib/data/network/end_point/end_point.dart:80` `/delivery/change-address/inf/` |
| `POST /expg-order/inf` | `tagby-app-2.0/lib/data/network/api_getters.dart:38` `/expg-order/inf/` |
| `POST /expg-order/inf/calculate` | `tagby-app-2.0/lib/data/network/api_getters.dart:39` `/expg-order/inf/calculate/` |
| `POST /expg-order/inf/cancel` | `tagby-app-2.0/lib/common/constant/constants.dart:238` `/expg-order/inf/cancel/` |
| `POST /inf-recommend/create-job` | `tagby-frontend/apps/tagby/src/api/influencer/recommend.ts:137` `/inf-recommend/create-job/` |
| `POST /inf-recommend/delete-all-result` | `tagby-frontend/apps/tagby/src/api/influencer/recommend.ts:159` `/inf-recommend/delete-all-result/` |
| `POST /inf-recommend/delete-result` | `tagby-frontend/apps/tagby/src/api/influencer/recommend.ts:149` `/inf-recommend/delete-result/` |
| `POST /influencer/withdraw/reason` | `tagby-app-2.0/lib/features/main_tab/my_page/settings/withdrawal/reason_etc_screen.dart:64` `/influencer/withdraw/reason/`<br>`tagby-app-2.0/lib/features/main_tab/my_page/settings/withdrawal/withdrawal_reason_selection_screen.dart:186` `/influencer/withdraw/reason/`<br>+1 more |
| `POST /manage/compt/` | `tagby-admin-front/src/views/campaign/CampaignStoreModule.js:53` `/manage/compt/`<br>`tagby-admin-front/src/store/tagby/compt.js:10` `/manage/compt/` |
| `POST /order/calculate` | `tagby-commerce-2.0/src/views/OrderPage.vue:1327` `/order/calculate/` |
| `POST /order/calculate/inf` | `tagby-app-2.0/lib/data/network/api_getters.dart:41` `/order/calculate/inf/` |
| `POST /order/cancel/inf` | `tagby-app-2.0/lib/common/constant/constants.dart:237` `/order/cancel/inf/`<br>`tagby-app-2.0/lib/data/network/end_point/end_point.dart:111` `/order/cancel/inf/` |
| `POST /order/pay/inf` | `tagby-app-2.0/lib/data/network/api_getters.dart:43` `/order/pay/inf/` |
| `POST /product/detail/inf` | `tagby-app-2.0/lib/features/main_tab/market/screen/legacy_market_detail_screen.dart:126` `/product/detail/inf/` |
| `POST /product/list/best-selling` | `tagby-app-2.0/lib/features/main_tab/home/best/best_selling_screen.dart:61` `/product/list/best-selling/` |
| `POST /product/list/inf` | `tagby-app-2.0/lib/features/main_tab/home/best/best_selling_screen.dart:50` `/product/list/inf/`<br>`tagby-app-2.0/lib/features/main_tab/market/screen/market_screen.dart:100` `/product/list/inf/` |
| `POST /product/list/recent-register` | `tagby-app-2.0/lib/features/main_tab/home/recent_registered_item_screen.dart:49` `/product/list/recent-register/` |
| `POST /resolution/claim-detail-request/{pk}/submit` | `tagby-app-2.0/lib/common/constant/constants.dart:273` `/resolution/claim-detail-request/$requestIndex/submit/`<br>`tagby-app-2.0/lib/data/network/end_point/end_point.dart:106` `/resolution/claim-detail-request/$requestIndex/submit/` |
| `POST /resolution/claim/` | `tagby-app-2.0/lib/common/constant/constants.dart:244` `/resolution/claim/`<br>`tagby-app-2.0/lib/data/network/end_point/end_point.dart:99` `/resolution/claim/` |
| `POST /resolution/claim/{pk}/create-objection` | `tagby-app-2.0/lib/common/constant/constants.dart:246` `/resolution/claim/${claimIdx}/create-objection/`<br>`tagby-app-2.0/lib/data/network/end_point/end_point.dart:104` `/resolution/claim/${claimIdx}/create-objection/` |
| `POST /resolution/claim/{pk}/perform-action` | `tagby-app-2.0/lib/common/constant/constants.dart:281` `/resolution/claim/$claimIdx/perform-action/`<br>`tagby-app-2.0/lib/data/network/end_point/end_point.dart:103` `/resolution/claim/$claimIdx/perform-action/` |
| `POST /sns/verify-youtube-handle/inf` | `tagby-app-2.0/lib/common/constant/urls_const.dart:191` `/sns/verify-youtube-handle/inf/`<br>`tagby-app-2.0/lib/data/network/api/sns_api.g.dart:183` `/sns/verify-youtube-handle/inf/` |
| `PUT /campaign-item/v2/update` | `tagby-frontend/apps/tagby/src/api/campaign/create/index.ts:325` `/campaign-item/v2/update/` |
| `PUT /influencer/del-login` | `tagby-app-2.0/lib/data/network/api_getters.dart:25` `/influencer/del-login/` |
| `PUT /payment/billing/password/inf` | `tagby-app-2.0/lib/data/network/api_getters.dart:37` `/payment/billing/password/inf/` |

## Weak URL Hit

These hits are not strong API-call evidence.

| API | Observed hits | Review note |
| --- | --- | --- |
| `POST /recommend/` | `tagby-frontend/apps/tagby/vite.config.js:45` `/recommend`<br>`tagby-frontend/apps/tagby/src/components/tools/hooks/useContentMarketingTools.ts:65` `/recommend`<br>`tagby-frontend/apps/tagby/src/components/common/design-system/organisms/navigation/LandingGNBSubMenus.vue:90` `/recommend`<br>`tagby-frontend/apps/tagby/src/views/tools/instagram/dm/detail.vue:589` `/recommend`<br>`tagby-frontend/apps/tagby/src/router/routes/adv.ts:281` `/recommend`<br>+1 more | Only front-end route/navigation strings were found; no API-call context found in scanned client code. |

## Example Only

| API | Evidence | Review note |
| --- | --- | --- |
| `ANY /nicepay/post-process/mobile/` | `tagby-commerce-2.0/src/components/Example/NicepayAuthPay.vue:115` `/nicepay/post-process/mobile/` | Example/demo path only; not counted as live client usage. |
| `POST /auth/change-pwd/adm` | `tagby-admin-front/src/views/example/pages/authentication/ResetPassword-v2.vue:239` `/auth/change-pwd/adm/` | Example/demo path only; not counted as live client usage. |
| `POST /manage/admin/reset-password` | `tagby-admin-front/src/views/example/pages/authentication/ForgotPassword.vue:138` `/manage/admin/reset-password/` | Example/demo path only; not counted as live client usage. |

## No Client Evidence

No matching endpoint evidence was found in scanned client repos. These are client-side unused candidates only; check external/server/internal callers before deleting provider code.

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
