# 可选诊断 SDK

当前版本及发布边界统一见 [README](../README.md)。

> 历史准备记录：2026-10-24：Maven、iOS Pods 与 OHOS HAR 的元数据已统一为 `1.0.0` 未发布候选，待 Jenkins 构建与精确发布消费验收；下方 rc.19 / rc.20 坐标记录既有版本，厂商依赖、授权与宿主合同不变。

`0.2.0-rc.19` 以独立 Maven 组件提供 Bugly、友盟适配。默认 `DiagnosticSdkProvider.NONE`；core 不传递任何供应商 SDK 依赖。两种供应商均先使用已有本地 diagnostics；未配置、品牌/环境不符、未获隐私授权或初始化抛错时不转发远程日志。

## 依赖与职责

| 平台 | Bugly 入口 | 友盟入口 |
| --- | --- | --- |
| Android Maven | `diagnostics-bugly` rc.19 | `diagnostics-umeng` rc.19 |
| iOS Git Pod | `GYDiagnosticsBugly` + `GYDiagnosticsSdk` 同仓 rc.19 | `GYDiagnosticsUmeng` + `GYDiagnosticsSdk` 同仓 rc.19 |
| OHOS Release HAR rc.20 | `DiagnosticsCore-0.2.0-rc.20.har` + `DiagnosticsBugly-0.2.0-rc.20.har` | `DiagnosticsCore-0.2.0-rc.20.har` + `DiagnosticsUmeng-0.2.0-rc.20.har` |

既有 Maven / 全部 iOS Git Pods 为 rc.19，OHOS HAR 配套 rc.20；各渠道以精确 Release 和消费门禁为准。rc.16 扩展 OHOS 完整运行配置载荷，原有四参构造器和无载荷请求保持兼容；rc.14/rc.15 的 Android 依赖修复继续保留。友盟 APM 同样漏声明 OkHttp/Okio，故适配组件显式包含 OkHttp 5.2.1，不能依赖宿主刚好已有网络库。BuglyPro AAR 保留 SSE 类型引用但其 POM 漏声明，故 Android 适配组件补齐 OkHttp SSE 5.2.1；即使关闭性能 monitor，R8 仍需解析这些类型，不能在宿主用忽略规则代替真实依赖。

对外只发布 Bugly、友盟两个供应商适配组件；每个组件整体引入厂商 SDK，宿主默认选择 `none`，本期提供 `bugly` / `umeng`，不按崩溃/日志再拆包。能力开关控制初始化和日志转发，关闭开关不代表厂商二进制代码被剔除。

Android 宿主仅调用 core 的 `installedAndroidDiagnosticSdkBridge(context)`；组件通过标准 SPI 注册且提供混淆保留规则。iOS 不同供应商 Pod 均公开同一 `GYDiagnosticsProvider` 模块与工厂，一次只链接一个实现。OHOS HAR 均公开 `createDiagnosticSdk()`。因此换供应商只改依赖和构建参数，不修改业务日志、授权或生命周期流程。provider 使用开放的安全字符串，无需修改 core 枚举或宿主白名单；新供应商的必填项、SDK 版本和能力差异由组件维护。

iOS 厂商二进制含静态 XCFramework。使用默认动态 `use_frameworks!` 的宿主，须在已有 `pre_install` 中按 `product_module_name == 'GYDiagnosticsProvider'` 将对应 target 设为 `Pod::BuildType.static_framework`；公共 `GYDiagnosticsSdk` 无需一起改成静态。该条件按统一模块名处理，换供应商不改名单；不要新增第二个 hook 覆盖已有接线。

KMP 公共契约位于 `io.github.gycrosskit.diagnostics.sdk`；Android 具体适配器由所选模块自动提供，宿主不 import 供应商类型。iOS 三个新 Pod 都只包含 Swift，不依赖宿主 `Shared` framework；宿主保留跨语言薄桥。OHOS 三个 HAR 只含 ArkTS，不打入另一份 Kotlin runtime；`diagnostics-kuikly` 持有 Renderer 线程调度、页面销毁/重建与同一进程初始化结果的衔接。

## 通用配置

`DiagnosticSdkConfiguration` 不区分供应商类型；`appId` / `appKey` / `channel`、崩溃/日志/性能开关由适配器映射到各平台 SDK。
当前 [Bugly 专业版](https://bugly.tds.tencent.com/docs/sdk/android/)需要 App ID + App Key，
[友盟](https://devs.umeng.com/docs/193624/detail/194590)使用 App Key + channel。具体客户端值仍须按供应商与平台申请，不能因字段同名而互用。
宿主已有的品牌、构建类型、版本、build number 和授权后的安装标识作为运行上下文传入；组件不维护品牌清单或业务环境配置。
配置中的 `brandId` / `environment` 另表示凭据适用范围，须与真实上下文匹配，不应直接复制当前构建值来绕过校验。
`environment` 为 `debug` / `qa` / `release`；后端 test/production、推广渠道、厂商服务区域分别处理。
旧 iOS rc.13 不透传品牌/环境；rc.17 补齐 Android / iOS 友盟自定义维度，具体映射和未验收边界见下节。OHOS 友盟仍没有覆写安装标识、版本/build 或同等业务维度的公开入口。
core 的 Android runtime 显式提供同版 `kotlinx-coroutines-android`，确保极简宿主也能使用初始化入口的 Main dispatcher；不依赖宿主恰好引入 UI 协程。
需要严格隔离时应使用对应项目凭据；不复用 channel 充当品牌或环境，也不把统一接口说成各 SDK 元数据能力完全相同。
客户端配置不包含控制台 Token、符号上传密钥或服务端 API 凭据；新供应商所需参数由其适配组件维护。

配置来源与 SDK 依赖选择应分开：宿主可由现有配置接口/缓存提供同一份运行配置，接口只能启用包内已有且受支持的实现。
配置获取和持久化由宿主负责；组件只接受进程首次有效快照。分别验证配置范围、隐私准入和能力；
初始化后更换凭据、厂商或关闭采集的语义取决于真实 SDK，不承诺热重配。

rc.16 的 OHOS 配置补丁扩展现有 `initialize` 请求：Kotlin 透传完整 `configuration`，原生 Module 校验类型、品牌、环境、安装 provider 和能力后冻结首次有效快照；同配置及安装身份的页面重接复用同一 Promise，异配置或身份明确拒绝。旧请求不带载荷时仍使用构建配置，失败 Promise 也不自动重试。
宿主打包选择须独立于运行配置；原生 Runtime 第五个可选参数 `installedProvider` 声明包内唯一实现，省略时沿用构建配置的 provider，兼容现有四参调用。缺客户端参数时可保留显式选中的 SDK 而以 `none` 运行；接入配置接口前升级到包含此补丁的新 Maven/HAR，并传入真实安装选择。rc.16 源码提交 `ccf549c` 已通过[远程源码门禁](https://github.com/gycrosskit/diagnostics/actions/runs/39010793210)，三个 HAR 已由真实 Hvigor 独立重新构建并校验源码 API 与摘要；rc.16 发布以本版源码、冻结归档和公开消费门禁为准，不以 rc.15 / 原生 rc.13 的旧回执代替，也不将编译与替身测试当作设备或真实接口下发验收。
`configure` 只接受首次调用；接口/缓存必须先解析为确定快照，不能先用 `none` 占位再等待网络重复配置。

<a id="友盟品牌与环境维度本轮未发布"></a>

## 友盟品牌与环境维度（rc.17）

rc.19 的隐私补丁：Android Common `10.0.1` 在现有宿主授权准入之后先调用 `preInit(context, appKey, channel)` 准备上下文，再调用 `submitPolicyGrantResult(context, true)` 和 `init`。授权调用会创建 sender，提前执行会令其首次初始化拿不到上下文，注册报文留在待发队列；这不替代宿主隐私同意。iOS Common `7.6.8` 在初始化前显式关闭默认开启的 ASA token 采集，同时保持统计关闭。旧 Maven rc.18 / iOS Pods rc.17 不含这两处补丁，不能把本地替身测试视为已发布版本或真实收数验收。

启用前，宿主隐私政策及第三方 SDK 清单应披露友盟 U-APM 的实际用途、数据类型与供应商隐私政策；仅传入合成验收日志，品牌/环境字段不应包含账号或其他用户信息。厂商接口调用与开关检查不等于合规审查通过；实际采集、撤回授权及控制台能力须另验收。

Android APM `2.1.0` 在 `UMConfigure.init` 返回后通过 `UAPMCustomMapping` 写入 `s1=brandId`、`s2=environment`。
iOS UMAPM `2.0.7` 在 `UMConfigure.initWithAppkey` 返回后通过 `UMAPMCustomData` 的 `.key1` / `.key2` 写入同一约定，再调用 `UMCrashConfigure.update`；组件公开头补充 `UMAPMCustomData.h`。
`GYDiagnosticSdkConfiguration` 新增默认空的 `brandId` / `environment`，保留旧 Swift 调用的源码兼容；宿主只把已校验的 KMP 同名字段透传，不调用友盟 API。
`environment` 仅表示 `debug` / `qa` / `release` 构建类型；版本和 build number 保持原映射，`channel` 仍是分发渠道。
这些字段不替代现有品牌/环境适用范围校验；复用 AppKey 时也不能用通配品牌绕过检查。

官方 Android / iOS 接口提供 10 个 String 维度，可用于错误个例筛选及分布；普通 `addCustomInfo` 不等于可检索维度。自定义维度的展示和筛选取决于控制台权限及维度名称配置，本轮不修改后台。内建 App 包名筛选是另一入口：2026-10-20 核对 Android / iOS 免费版崩溃页可打开该筛选且无升级提示，但暂无样本；免费版仅提供今日基础崩溃洞察，不能据此承诺历史数据、告警或自定义维度免费。共用同一包名的品牌无法靠包名区分。
维度在 SDK 初始化后设置，初始化前或设置前的早期崩溃不承诺携带标签；初始化返回也不证明后台已收数。
多独立包共用 AppKey 的完整支持、按品牌计算崩溃率分母、聚合隔离、独立告警及多品牌符号表匹配仍须分别验收，不能仅凭个例筛选承诺隔离。
这些 Swift 参数从 rc.17 提供；接入本轮版本时，同 Git source 的全部 diagnostics Pod tag 应统一为 rc.19，Maven 保持 rc.19，OHOS HAR 配套 rc.20。发布结果以不可变 tag、冻结归档和公开消费门禁为准，不修改旧发布版本。

### 鸿蒙 Common 与 ANR

Common `1.2.0` 的 `Uma.bindContext` 在使用传入参数前仍读取应用资源 `rawfile/umconfig.json`；缺失时内部捕获异常并返回，`agree()` 返回不代表插件已安装。使用本版公开 HAR 的应用须提供此资源，可仅含 `{}`，AppKey/channel 继续从私有参数传入。资源存在、初始化回执、系统异常事件及云端收数须分别核对。

**rc.20 鸿蒙 HAR（沿用 rc.19 运行时源码行为）**固定 `@umeng/common:1.2.0` / `@umeng/analytics:1.2.12` / `@umeng/apm:1.5.0`。按[官方集成方案](https://devs.umeng.com/docs/193624/detail/2835970)补齐 `InternalPlugin + ApmPlugin`；Common 发布包明确要求配合 analytics 使用。仍用 `core.Uma.bindContext → core.Uma.agree`，不调用会自动加入 `SourcePlugin` 的 `analytics.preInit`。已发布 rc.16 HAR 只有 APM 插件，不含此修复。

2026-10-21 查询[Common 官方 Registry](https://ohpm.openharmony.cn/ohpm/@umeng/common)最新为 `1.2.0`，不存在 `1.2.2`；该历史版本号存在于独立的 [analytics 包](https://ohpm.openharmony.cn/ohpm/@umeng/analytics)。后台 ANR 提示“Common ≥1.2.2”与公开信息及独立包 Common1.2.0 的真实入库冲突，不能据此升级未发布版本，也不能猜测提示所指包名；通用最低版本仍待官方澄清。
实际 HAR 的静态调用链是 `Uma.agree → ApmPlugin.agree → worker → LogBuilder.initialize → watchdog → hiAppEvent.addWatcher(APP_FREEZE) → AppFreezeHandler.handleAppFreeze`。
`enableJSCatch=false` 不关闭 APP_FREEZE watcher。`agree` 会捕获插件异常，worker 初始化又是异步的；系统故障附件、远端开关/采样仍影响收数，因此完成 Promise 或 HTTP200 不等于已验收 ANR。

独立合成验收包的上述三包组合已取得 native、完整 ANR 故障日志的真实入库及包名筛选证据；APM-only 在保留同一 UMID 后也能入库，但不证明首次安装身份初始化、启动/活跃计数、比率分母或告警可靠。初次 APM-only 未入库最有证据支持的候选原因是缺少身份/统计初始化链路，不能断言 UMID 为空是唯一服务端拒绝条件。此设备对照不是本轮源码候选的 HAR、远程 CI 或业务宿主验收。

#### 鸿蒙隐私准入

组件继续复用 `DiagnosticSdkRuntime.initialize(..., privacyGranted, ...)`，Module 只接受显式布尔 `true`；在验证授权、品牌/环境、安装 provider 与能力之前不调用工厂或创建插件。授权后才注册 InternalPlugin/APM、等待 `agree()`；同配置复用进程 Promise，失败不自动重试。不新增第二套授权状态，也不由组件替用户同意。适配器的 `initialize` 属于门禁后的厂商边界，宿主须经 Runtime/Module 调用，不能直接调用它绕过准入。

`privacyGranted` 由宿主保证已覆盖**性能监控与 App 数据统计分析（启动/会话统计）**；旧纯崩溃授权不能自动等同新增统计用途。升级前应同步第三方 SDK 清单及隐私政策，披露接收方、实际用途/字段和[APM 鸿蒙隐私指南](https://devs.umeng.com/docs/147377/detail/2847371)、[统计鸿蒙隐私指南](https://devs.umeng.com/docs/147377/detail/2773230)的供应商说明，再向 Runtime 提供用户真实的同意结果；本轮不修改业务政策或宿主接线。

InternalPlugin 是 AnaPlugin 的公开别名，会发送启动、session ID、会话起止及身份/应用上下文，不是仅申请 UMID 的无统计插件。APM 与统计共享部分设备标识和网络字段，不把所有字段笼统说成新增。`disableOAID=true` 不关闭 AAID、ODID、UMID 或会话统计；组件不请求 `APP_TRACKING_CONSENT`，关闭 SDK 调试日志、卡顿 HiLog 与剩余磁盘采样，但不承诺无标识或无统计。`performance=false` 仍只表示本期不接独立性能接口，不能解释成关闭上述统计或 SDK 自带崩溃上下文采样。

当前 Runtime 只提供初始化准入，不提供已初始化后的组件级停采/撤回 API。再次传入 `privacyGranted=false` 会拒绝该次初始化，但不能撤销此前已安装的观察器。宿主必须单独设计并验证撤回后的真实停采、持久化与后续进程禁用；未验证前不能宣称支持立即撤回停采。本轮不扩大公共 API 或改业务宿主。

鸿蒙后台崩溃及 ANR 页面均有 App 包名筛选，业务品牌可在独立 `bundleName` 前提下候选映射；共用技术宿主包名的品牌不能仅靠包名区分。
本轮只改组件候选的 analytics 依赖和接线，不改业务包名、后台或已发布制品；没有真实多品牌包收数，不能承诺包名筛选同时隔离比率分母或告警。鸿蒙仍须 `remoteLogs=false`、`performance=false`。

## 最小进程接线

```kotlin
// configuration 由构建配置提供；none 是默认值。
processScope.launch {
    DiagnosticSdkRuntime.configure(configuration, brandId, buildType, versionName, buildNumber, installedBridgeFactory) {
        awaitPrivacyAuthorization()
        if (isPrivacyAuthorized()) stableInstallId() else null
    }
}
// 复用现有 Logger，先本地落盘，再转发远程副本。
DiagnosticSdkRuntime.writeLog("ERROR", "LiveEntry", safeBusinessMessage)
```

授权与安装标识属于宿主；回调必须等待持久化隐私同意，并在生成/读取身份后再次核对授权。使用进程作用域，不让临时页面取消初始化。SDK 只初始化一次，失败不自动循环重试；`INITIALIZED` 只代表初始化 API 已结束，不代表控制台接收成功。不要在宿主再建一套日志落盘/上传队列。日志会过滤已知凭据并限制 4096 UTF-8 字节，队列最多 64 条，拥塞丢旧远程副本；语义脱敏仍由日志调用方负责。

Android 启用第三方崩溃时先交出本地实时 handler，明确抛错恢复原 handler；仅远程日志则保留本地 crash。iOS native `beforeStart` 仅在第三方 crashes=true 时停止现有原生 collector。OHOS Ability 前后台/销毁转发到进程 runtime，页面只注册 Module，不能拥有 SDK 初始化 Promise。

## 能力边界

| 能力 | Android | iOS | OHOS |
| --- | --- | --- | --- |
| Bugly 崩溃 | Java / Native / ANR | CrashMonitor | 固定厂商 HAR 声明最低 API12；组件候选最低 API14，设备另验 |
| Bugly 远程回捞 | TDOS；可仅日志 | TDOS；可仅日志 | TDLog / TDDiag；可仅日志 |
| 友盟崩溃 | Java / Native / ANR | crash 与 block 同一开关 | APM 崩溃能力 |
| 友盟远程回捞 | ULog / U-APM；可仅日志 | UAPMLog；可仅日志 | 公开 SDK 无接口，明确 Unsupported |
| 性能分析 | 本期预留，performance=true 明确拒绝 | 同左 | 同左；友盟内部仍有不可独立关闭的 CPU/内存崩溃上下文采样 |

`crashes` 默认 true、`remoteLogs` 默认 true、`performance` 默认 false；provider 默认 none，因此三个默认字段不会触发 SDK。所有能力 false 不初始化。按需引入是在构建时选择依赖并在授权后启用；不提供安装后动态下载 SDK 或随意卸载进程 crash handler。

供应商回捞缓存与本地待上传批次独立，不读取或确认删除本地 pending 原件。iOS TDOS 使用固定私有日志目录的白名单 packer；Android TDOS / OHOS TDDiag 没有公开的指定路径文件过滤接口，控制台还具备指定路径取文件能力，必须限制控制台权限。缓存额度来自厂商：Android Bugly 5 MiB / 文件、1 天、最小总量 200 MiB；iOS TDOS 10 天 / 50 MiB。友盟按其 SDK / 控制台策略管理。

## 验证入口

源码验证入口为[统一远程验证（Jenkins）](https://github.com/gycrosskit/.github/blob/main/docs/统一远程验证.md)，验证合同包括：core 并发/授权/队列/脱敏测试，两个 Android 适配模块行为测试与 none/Bugly/友盟三组真实 R8 消费，真实 Native 编译与独立 Pod lint，OHOS Runtime/Module 和 Renderer 生命周期测试。候选冻结/私有消费与精确 Tag/候选公开消费分别按[发布流程](https://github.com/gycrosskit/.github/blob/main/docs/发布流程.md)使用独立 package/release Job；冻结归档与公开 Maven 全量校验后，由 `verification-consumer` 仅消费精确发布坐标；宿主另验证 none 和选中供应商工厂。

当前 `1.0.10` HAR 候选最低 API14、target API22，三个包同版同 SHA；固定 Bugly `0.7.2`、Common `1.2.0`、analytics `1.2.12`、APM `1.5.0` 的正式 HAR 均声明 compatible API12、生成 min `50000012`。Bugly/Common 含厂商 native 库，此声明不证明 API14 设备运行或后台上报；本轮不升级厂商 SDK。

历史 rc.20 HAR 工程使用 HarmonyOS6.0.2 / API22 的 target/compatible 与 model，真实工具版本另记于 provenance。HAR 只接受真实 Hvigor `assembleHar` 输出并校验源码、版本、API22 和依赖；源码 ZIP 不算 HAR。OHPM 未审核上架前使用不可变 Release HAR，不能宣称 Registry 可用。源码测试、SDK 编译、远程消费、设备启动和真实后台回捞分别记录；无配置时不运行真实 SDK 上报。
