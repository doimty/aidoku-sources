# 源可用性测试（2026-12-24）

方法：从每个 .aix 的 Payload/source.json 取源站 URL，并发请求首页（6s 超时，iPhone UA），失败者 curl 复测。注意：测试机为海外 VM 出口，部分中文站对海外 IP/机房 IP 返回 403/断连/超时，Aidoku 真机（国内网络）结果可能不同；403 多为 Cloudflare/防爬，不等于源已失效。

## 可达（21）

- GoDa漫畫（zh.godamh）https://godamh.com → 200 https://godamh.com CF?
- G站漫画（zh.godamanga）https://godamh.com → 200 https://godamh.com CF?
- HO5HO（zh.ho5ho）https://www.ho5ho.com → 200 https://www.ho5ho.com CF?
- Komiic漫画（zh.komiic）https://komiic.com → 200 https://komiic.com CF?
- Māngabz（zh.mangabz）https://mangabz.com → 200 https://mangabz.com CF?
- NoyAcg（zh.noy1）https://noy1.top → 200 https://noy1.top CF?
- zero搬运网（zh.zerobywns）https://zerobyw.github.io → 200 https://zerobyw.github.io
- 再漫画（zh.zaimanhua）https://www.zaimanhua.com → 200 https://www.zaimanhua.com
- 动漫狂（zh.cartoonmad）https://www.cartoonmad.com → 200 https://www.cartoonmad.com
- 包子漫画2（zh.baozimh2）https://baozimh.org → 200 https://baozimh.org CF?
- 哔咔漫画（zh.manhuabika）https://manhuabika.com → 200 https://manhuabika.com CF?
- 哔哩漫画（zh.bilicomic）https://www.bilimanga.net → 200 https://www.bilimanga.net
- 喜漫漫画（zh.favcomic）https://www.favcomic.com → 200 https://www.favcomic.com CF?
- 拷贝漫画（zh.copymanga）https://www.mangacopy.com → 200 https://www.mangacopy.com/h5 CF?
- 歪瑞古德漫画（zh.veryim）https://www.veryim.com → 200 https://www.veryim.com
- 漫客栈（zh.mkzhan）https://www.mkzhan.com → 200 https://www.mkzhan.com
- 漫小肆韩漫（zh.msxhm）https://www.freexcomic.com → 200 https://www.freexcomic.com CF?
- 漫画人（zh.manhuaren）https://www.manhuaren.com → 200 https://www.manhuaren.com
- 皮皮漫画（zh.pipimanhua）http://www.pipimanhua.com → 200 http://www.pipimanhua.com CF?
- 禁漫岛（zh.52jmd）https://jmd52.com → 200 https://91jmd.com/ CF?
- 紳士漫畫（zh.wnacg-com）https://www.wnacg.com → 200 https://www.wnacg.com CF?

## 本机不可达/异常（19，保留未删，等真机验证）

- 18漫画（zh.18mh）https://18mh.org → HTTP 403；海外出口断连/超时，疑似地域或防爬拦截
- 36漫画（zh.36mh）https://www.qimiaomanhua.com → FAIL RemoteDisconnected Remote end closed connection without response；海外出口断连/超时，疑似地域或防爬拦截
- Hanime1.me（zh.hanime1）https://hanime1.me/comics → HTTP 403；海外出口断连/超时，疑似地域或防爬拦截
- MYCOMIC（zh.mycomic）https://mycomic.com/cn → HTTP 403；海外出口断连/超时，疑似地域或防爬拦截
- ManHuaGui（zh.manhuagui）https://www.manhuagui.com → FAIL TimeoutError The read operation timed out；海外出口断连/超时，疑似地域或防爬拦截
- cc漫画网（zh.qiruiyaoye）https://www.qiruiyaoye.cn → FAIL RemoteDisconnected Remote end closed connection without response；海外出口断连/超时，疑似地域或防爬拦截
- 包子漫画（zh.baozimh）https://www.baozimh.com/ → HTTP 403；403 防爬；同站 baozimh.org 的包子漫画2 可达
- 包子漫画1（zh.baozimh1）https://www.baozimh.com → HTTP 403；403 防爬；同站 baozimh.org 的包子漫画2 可达
- 包子漫畫（zh.baozimanhua）https://www.baozimh.com/ → HTTP 403；403 防爬；同站 baozimh.org 的包子漫画2 可达
- 古风漫画（zh.gufengmh）https://www.gufengmh.com → FAIL RemoteDisconnected Remote end closed connection without response；海外出口断连/超时，疑似地域或防爬拦截
- 嗨皮漫画（zh.happymh）https://m.happymh.com → FAIL RemoteDisconnected Remote end closed connection without response；海外出口断连/超时，疑似地域或防爬拦截
- 巴卡漫画（zh.bakamh）https://bakamh.com → FAIL TimeoutError The read operation timed out；海外出口断连/超时，疑似地域或防爬拦截
- 漫画DB（zh.manhuadb）https://www.manhuadb.com → FAIL TimeoutError The read operation timed out；海外出口断连/超时，疑似地域或防爬拦截
- 漫画吧（zh.gmh8）https://www.gmh8.com → FAIL RemoteDisconnected Remote end closed connection without response；海外出口断连/超时，疑似地域或防爬拦截
- 看漫画（zh.kanman）https://www.kanman.com → FAIL TimeoutError The read operation timed out；502，源站网关异常
- 绅士漫画（zh.wnacg）https://www.wnacg01.cc → FAIL RemoteDisconnected Remote end closed connection without response；海外出口断连/超时，疑似地域或防爬拦截
- 言耽社（zh.yandanshe）https://yandanshe.com → FAIL RemoteDisconnected Remote end closed connection without response；海外出口断连/超时，疑似地域或防爬拦截
- 酷看漫画（zh.kukanmanhua）https://www.kukanmanhua.com → HTTP 404；源站返回 404，疑似站点改版/路径变更
- 韩漫库（zh.se8）https://se8.us → FAIL TimeoutError The read operation timed out；海外出口断连/超时，疑似地域或防爬拦截

## 已修复

- zh.bilicomic / zh.komiic / zh.mycomic：上游 index 版本过期（文件 404），已修正为仓库实际新版 v4/v3/v2 纳入，源站测试可达（bilicomic、komiic 200；mycomic 403 防爬）。

## 深修批次 A/B（2026-12-24）

- ✅ zh.18mh v2：换镜像 m.18mhx.com，全链路 200 验证。
- ✅ zh.baozimh v2 / zh.baozimh1 v6 / zh.baozimanhua v4：包子系换 webmota.com 镜像，API/首页/搜索验证 200。baozimh 已存 mirror 选择的老用户需在源设置里手动切。
- ✅ zh.kanman v2：搜索改走 m.kanman.com，列表/详情/章节 API 验证 200。
- ❌ 保留未删：zh.mycomic、zh.hanime1（Cloudflare IP 封锁/挑战，无镜像，legacy SDK 不支持 WebView 验证，真机可能可开）；zh.kukanmanhua、zh.36mh、zh.qiruiyaoye、zh.gufengmh（域名失效/过期/注销，站死）；zh.happymh（DNS 撤除，站方下线，待复活）。
- 批次 C（bakamh/manhuadb/gmh8/wnacg/yandanshe/se8/manhuagui）深修中。

## 深修批次 C（2026-12-24）

- ✅ zh.wnacg v5：wnacg01.cc 域名死，换 www.wnacg.com，加可改址设置（发布页 wnacglink.com）。
- ✅ zh.bakamh v3：站搬家更名 MIWU迷雾漫画 miwumh.com，路径/选择器更新；⚠️ 章节页登录锁，页列表可能为空，列表/详情/目录可用。
- ✅ zh.manhuagui v6：站存活，本机出口被封；加简/繁镜像 www/tw.mhgui.com 设置，本机不可验，待真机。
- ❌ 保留未删：zh.manhuadb（域名被劫持跳博彩）、zh.gmh8（站亡）、zh.yandanshe（域名过期易主）、zh.se8（疑地域掐断，se8.lat 疑第三方镜像未重指向）。
