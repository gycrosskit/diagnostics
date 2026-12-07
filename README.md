# GY CrossKit Diagnostics

新版 Maven 发布由 Jenkins 生成同版本归档、`source-receipt.json` 和 `SHA256SUMS`。JitPack 核对标签来源、归档尺寸和摘要后安装同一份制品。历史发布按原版本 Tag 复验。

Kuikly 由宿主统一选择版本；组件构建基线、允许范围及消费验证边界见[功能与平台差异](docs/功能与平台差异.md#kuikly-版本与宿主选择)。

## 一期批次来源源码候选（未发布）

以 `6f21c533ac116bbe2378e634c881440e9c213d8e` 为基线，`DiagnosticBatch` 新增可选 `source`：本次成功冻结活动文件为 `FROZEN`，同实例重复选择已观察且 id/文件快照一致的批次为 `REUSED`；空批次、首次历史导入或重启恢复等缺证据场景为 `null`（未知）。判断与批次选择共用 Store 锁，不增加持久 marker，也不改变批次 id、文件快照、确认删除或上传时机。

Android/iOS/OHOS 共用 Kotlin core；Swift 从 KLIB 导出读取新属性，现有 ArkTS/Kuikly SDK 桥不承载批次。App 需要把来源接到既有批次日志，缺字段保留未知，接续上传判据另行验收。字段合同、当前候选验证与未覆盖边界见[功能与平台差异](docs/功能与平台差异.md#一期批次来源候选)和[接入指南](docs/接入指南.md#批次来源源码候选)。候选未更新渠道版本，不能据此认定当前远程制品已提供该字段。

## 现有渠道与历史准备

统一版本候选为 `1.0.7`：Maven、四个 iOS Git Pods / Swift Package 与三个 Harmony HAR 同版，Bugly/Umeng adapter 精确依赖 Core `1.0.7`。保留 `1.0.6` 的 Tag、三个已发布私仓 HAR 和全部原记录；该版本的 JitPack 已缓存缺少 GitHub Maven 资产导致的构建失败，不删除缓存、不覆盖既有版本。本轮仅更新版本声明和发布说明，沿用已验证的 iOS 构建配置及 Python 3.5 归档校验修复，生产功能、厂商 SDK、Renderer 基线和隐私合同不变。新版本先完成本地验证，再经 `component-ci/release` 独立 Maven 任务发布并匿名核验三份 GitHub 资产；首次 JitPack 消费成功后再发布同版私仓 HAR 和 iOS 渠道。

Harmony 后续仅发布到受信私 OHPM，按 Core、Bugly、Umeng 的生产依赖顺序交付；私库三个包的 `1.0.6` 已完成精确字节确认，`1.0.7` 仍待发布；历史 HAR Release 或旧公网记录不能代算新版本私库发布完成。本地构建沿用项目入口，日常 CI 不串联测试或独立消费者；正式发布统一使用新版 `component-ci/release`，本地 package 不创建 Tag 或上传。

> 历史准备记录：2026-10-24 版本准备：Maven、四个 iOS Git Pods 和三个 OHOS HAR 的版本元数据统一为 `1.0.0` 未发布候选，Gradle consumer 默认版本同步为 `1.0.0`。下方 rc.19 / rc.20 安装示例及已发布证据保留，不能作为 1.0.0 已发布证明；候选公开消费须等精确 tag / Release / Registry 验收。

日常编译和打包调用本项目 `scripts/build.sh`，正式发布统一使用 `component-ci/release`，不串联 MR、测试或独立消费者。本地 SDK 验证、远程发布、精确消费和设备验收分别记录，历史运行结果不代算新候选。原 Actions 配置已退出使用，旧版本的操作与验收记录仅供历史复现。

本库提供 Core、可选网络/通知及 Bugly / 友盟适配，原生宿主和 Kuikly 复用公开能力。三端入口、公开功能组和设备验收边界见[功能与平台差异](docs/功能与平台差异.md)。

**既有配套版本：Maven / iOS Git Pods `0.2.0-rc.19`，OHOS HAR `0.2.0-rc.20`。** rc.19 包含 Android 友盟初始化顺序、iOS ASA 关闭与 OHOS InternalPlugin 修复，并保留 rc.18 的 Ktor 有效 `Content-Type` 和 `HttpResponse.recordDiagnosticsBody(bytes)`。默认 `none` 不引入供应商 SDK；真实品牌/环境维度与隐私准入合同保持不变。各渠道可用性须分别核对 [rc.19 Release](https://github.com/gycrosskit/diagnostics/releases/tag/0.2.0-rc.19) 与Jenkins 精确 SHA/版本发布回执。

OHOS rc.19 的真实 HAR 因缺少 LICENSE 文本被 Registry 拒绝，原 tag / Release 资产保留；rc.20 仅补齐原 Apache-2.0 许可文件与三包配套版本，不改变运行时 API。以独立 `ohos-0.2.0-rc.20` tag 固定源，rc.19 Release 仅追加带 rc.20 文件名的资产；Registry 上架、下载和消费另行核验。

rc.17 同时包含 Swift 直接消费快照的 `DiagnosticReadSnapshot.closeWithError()`，通过 NSError 返回关闭失败；Kotlin 继续使用 `use`，见[快照接入](docs/机制接入.md#原子只读-reader-快照rc12)。旧 rc.16 不含此入口和本次友盟维度；旧标签与归档不覆盖。

rc.20 OHOS 固定 Common `1.2.0` / analytics `1.2.12` / APM `1.5.0`，由 Common 公共入口注册 `InternalPlugin + ApmPlugin`，避开 `SourcePlugin`；仅在宿主同意性能监控及启动/会话统计用途后启用。API22 构建配置与真实 SDK 对齐；工具版本、源码及同轮 Core HAR 消费摘要随 Release 留存。披露、资源与 ANR 边界见[鸿蒙接入合同](docs/可选诊断SDK.md#鸿蒙-common-与-anr)。包名筛选不等于品牌独立比率或告警。

rc.19 的 Android 适配在真实授权准入内先 `preInit` 准备 Common 上下文，再同步授权并 `init`；iOS 在初始化前关闭 ASA token 采集。旧 Maven rc.18 / iOS Pods rc.17 / OHOS HAR rc.16 不含这些补丁，标签与归档保持不变。源码测试、内部真机证据和新版本公开消费分别验收。

rc.11 发布候选（2026-10-10，源自 PR #22，合入 `1f5c3abd2987a432f32037fa2b31864622706b60`）：`diagnostics-ktor` 增加 `DiagnosticStore.openFileChannel`，由宿主上传 scope 持有，有界读取并提供 EOF/close 屏障；此 API 首次进入 rc.11；发布与远程消费状态以精确 Release 和门禁回执为准。接线和验证范围见[逐文件上传](docs/接入指南.md#ktor-流式桥接rc11)。

应用私有滚动日志、诊断报告、稳定批次逐文件读取及可重试 TAR 导出。组件负责本地有界存储，宿主负责隐私准入、脱敏、后台调度、分享或上传。

历史版本 **0.2.0-rc.12** 首次增加原子只读快照、轮转安全的 ZIP/文本导出，以及 iOS/OHOS 有界 Throwable 格式化；用法见 [机制接入](docs/机制接入.md)。可选 [Ktor / OkHttp 网络采集](docs/网络诊断.md) 和通知模块与当前 Maven 保持同版；Header/Body 策略与 Body 额度由宿主控制，默认采用安全策略；四模块 JVM / Android AAR 字节码目标固定 Java 17。rc.12 原有 Swift Package / Git Pod 配套 **0.2.0-rc.1**。rc.13 新增原生适配 Pod 和纯 ArkTS HAR；Maven rc.14/rc.15 补齐 Android 供应商依赖和 Main dispatcher；详见[可选诊断 SDK](docs/可选诊断SDK.md)。

正式接入前确认对应精确 Release 和 Jenkins 精确版本远程消费验证 成功。源码测试、归档、公网文件与独立消费者的验收边界见 [自动回归门禁](docs/持续集成.md)；[完整审查](docs/完整审查.md) 保留 rc.5 的历史证据。

## 支持范围

| 平台 | 存储入口 | 可选采集与限制 |
| --- | --- | --- |
| Android API 24+ | `androidDiagnosticStore(Context)`，noBackupFilesDir | `AndroidCrashRecorder`：JVM 未捕获异常；`AndroidAnrMonitor`：系统 ANR 历史/主线程看门狗；`AndroidNativeCrashCollector`：API30+ native 退出历史，非 signal 捕获 |
| iOS | `iosDiagnosticStore()`，Library 并排除备份 | `GYDiagnosticsNative` ：MetricKit metrics/diagnostics JSON 与 NSException；iOS 14+，系统延迟投递 |
| OpenHarmony | `DiagnosticStore`，宿主传 filesDir 下专属目录 | `OhosCrashRecorder`：HiAppEvent API 12+，延迟 APP_CRASH / APP_FREEZE；分别分类 CRASH / HANG；存储无 ArkTS 桥，可选 SDK 桥见上文 |
| JVM | `DiagnosticStore` | 文件存储，无系统采集器 |

Kotlin **2.2.21-1.0.0** OHOS 工具链；依赖包含 OHOS 变体的 `kotlinx-io-core:0.9.0-1.0.0`。核心存储不依赖 Compose、Kuikly 或业务模块；可选 `diagnostics-kuikly` 单独依赖 Kuikly Renderer。

## 架构与调用流程

核心存储和平台采集分开启用；下面以稳定批次导出为主线，平台采集器只负责把报告交给存储。

```mermaid
flowchart TB
    Host["宿主<br/>准入、脱敏、后台调度"] --> Store["diagnostics-core<br/>DiagnosticStore"]
    Capture["可选平台采集<br/>Android JVM / ANR<br/>iOS MetricKit / NSException<br/>OHOS HiAppEvent"] --> Store
    Store --> Files["应用私有日志、报告与 pending"]
    Store --> Batch["稳定批次 / TAR / 逐文件 reader"]
    Batch --> Delivery["宿主分享 / 上传<br/>确认完成"]
    Host -. "按需接入通知" .-> DingTalk["diagnostics-dingtalk"]
```

```mermaid
sequenceDiagram
    participant H as 宿主后台队列
    participant S as DiagnosticStore
    participant F as 私有文件系统
    H->>S: append / recordReport
    S->>F: 串行有界落盘
    H->>S: prepareBatch()
    S->>F: 复用 pending 或冻结源文件
    S-->>H: DiagnosticBatch（id、files、owner）
    H->>S: exportBatch(batch, directory)
    S->>F: 流式写临时 TAR，成功后公开
    S-->>H: DiagnosticExport
    H->>H: 分享 / 上传
    alt 宿主确认完成
        H->>S: deleteExported(receipt)
        S->>F: 核验 owner、批次与归档后删除 pending
    else 失败或未确认
        Note over H,F: 保留 pending，重试同一批次
    end
```

```mermaid
classDiagram
    class DiagnosticStore {
        +prepareBatch() DiagnosticBatch
        +exportBatch(batch, directory) DiagnosticExport
        +openFile(batch, fileId) DiagnosticFileReader
        +deleteExported(export)
        +close()
    }
    class DiagnosticLimits
    class DiagnosticBatch {
        +String id
        +Long totalBytes
    }
    class DiagnosticFile {
        +String name
        +Long size
    }
    class DiagnosticExport {
        +String path
    }
    class DiagnosticFileReader {
        +read(maxBytes) ByteArray
        +close()
    }
    DiagnosticStore *-- DiagnosticLimits
    DiagnosticStore ..> DiagnosticBatch : 创建并校验 owner
    DiagnosticBatch *-- DiagnosticFile
    DiagnosticExport --> DiagnosticBatch
    DiagnosticStore ..> DiagnosticExport
    DiagnosticStore ..> DiagnosticFileReader
```

源码：[存储、批次与回执类型](diagnostics-core/src/commonMain/kotlin/io/github/gycrosskit/diagnostics/DiagnosticStore.kt)、[采集落盘门控](diagnostics-core/src/commonMain/kotlin/io/github/gycrosskit/diagnostics/ReportRecorder.kt)、[Android 采集](diagnostics-core/src/androidMain/kotlin/io/github/gycrosskit/diagnostics/AndroidCrashRecorder.kt)、[iOS 采集](ios-support/GYDiagnosticCollector.swift)、[OHOS 采集](diagnostics-core/src/ohosArm64Main/kotlin/io/github/gycrosskit/diagnostics/OhosCrashRecorder.kt)。

`DiagnosticStore` 是同步实例内串行 I/O；通用入口由宿主安排后台队列，Android/JVM 可选 [DiagnosticWriter](diagnostics-core/src/jvmSharedMain/kotlin/io/github/gycrosskit/diagnostics/DiagnosticWriter.kt) 才持有写入线程。批次/回执不能跨实例使用，reader 要单独关闭；先撤回平台采集，再关闭 store。iOS 新旧 MetricKit 入口共享[进程 owner](ios-support/MetricKitOwnership.swift)，OHOS watcher 关闭后不能重新安装；系统投递不等于即时上传。

## 安装

```kotlin
// settings.gradle.kts
dependencyResolutionManagement {
    repositories {
        google()
        mavenCentral()
        maven("https://jitpack.io") { content { includeGroup("com.github.gycrosskit.diagnostics") } }
        maven("https://maven.eazytec-cloud.com/nexus/repository/maven-public/")
    }
}
// commonMain.dependencies
implementation("com.github.gycrosskit.diagnostics:diagnostics-core:1.0.7")
```

以上 Maven `1.0.7` 坐标是未发布候选，公开前可继续使用 Maven `1.0.4`。系统采集独立启用：候选发布后，iOS 使用精确 Git tag `1.0.7` 下的 `GYDiagnosticsNative` Swift Package product 或同 tag 的 Git Pods，发布前沿用既有已验收的 iOS 版本。所有 diagnostics Pods 使用同一个 Git source/tag；不要同时把 `ios-support` 源码手动加入宿主 target。添加 Maven 依赖不会安装 Swift 采集器，新旧 Swift API 共用进程采集所有者，不能同时启动。详见[原生采集接入](docs/原生采集接入.md)。

## 最小使用

```kotlin
import io.github.gycrosskit.diagnostics.androidDiagnosticStore
import io.github.gycrosskit.diagnostics.ReportKind

val store = androidDiagnosticStore(applicationContext)
// 在宿主有界后台队列执行，文本由宿主先脱敏。
store.append("INFO/Startup: host-provided safe message")
val saved = store.recordReport(ReportKind.SYSTEM, safeDiagnosticText)
val batch = store.prepareBatch()
if (batch.files.isNotEmpty()) {
    val receipt = store.exportBatch(batch, privateExportDirectory)
    // 宿主分享/上传 receipt.path；失败时保留 receipt 和 pending。
    // 仅在宿主明确完成后：store.deleteExported(receipt)
}
```

类型及平台 factory 位于 `diagnostics-core`，具体 import、逐文件上传、Swift 错误处理及采集器见[接入指南](docs/接入指南.md)。`privateExportDirectory` 必须为应用私有绝对路径，位于 store 根目录之外；同一专属目录只由一个进程中的一个实例管理。

## 数据与生命周期

- 同步文件操作在实例内串行；宿主使用后台队列。默认日志每卷 5 MiB、共 5 卷，报告最大 512 KiB、最多 5 份，批次最多 20 文件 / 60 MiB；容量满不覆盖待确认报告。
- `prepareBatch` 冻结并复用 pending，重启后批次 id 保持稳定。逐文件 reader 必须关闭；全部上传成功后才 `acknowledgeBatch`。上传失败/部分成功保持批次，不自动删除。
- TAR 导出有界流式复制；`deleteExported` 验证归档与完整源文件后才删除 pending。删除 I/O 失败可能部分完成，剩余批次可重试，不承诺回滚删除。
- 先停止并撤回系统采集器，再关闭 store。OHOS 一个进程只允许一次成功安装采集器，关闭后不能重装；iOS 系统诊断为延迟投递，不承诺即时或必达。
- 落盘通知仅在保存成功后触发，不包含原文。回调应立即提交宿主队列，不同步等待另一个执行 close 的线程。Swift 文件 API 通过 `@Throws` 导出 NSError，包装层也需保留声明。

组件不自动采集账号、上传数据、请求用户授权、脱敏或触发模拟崩溃。实际 crash/hang 投递、后台生命周期和系统分享权限仍需真机验收。

## 0.2.0-rc.2 机制扩展

本版将 Android 唯一日志写入队列/flush/有界 Throwable、同一 store 的历史批次恢复、只读枚举/尾读/流式 ZIP 与文本导出、iOS 中立报告解析、Ktor 有界记录移入组件。可选 `diagnostics-dingtalk` 独立提供 Android/iOS/JVM/OHOS HTTPS/HMAC/替身可测传输；core 不依赖通知渠道。业务准入、文案与凭据仍在宿主。API、迁移例子与可删除宿主主体见[机制接入](docs/机制接入.md)。这些 API 从 `0.2.0-rc.2` 开始提供。

## 文档与反馈

- [接入指南](docs/接入指南.md)：容量、失败重试、采集器、逐文件协议与落盘通知。
- [原生采集接入](docs/原生采集接入.md)：Android ANR、Swift Package/Pod、薄宿主接线与验证边界。
- [开发与验证](docs/开发与验证.md) · [验证记录](VALIDATION.md) · [来源](SOURCE.md)。
- [Releases](https://github.com/gycrosskit/diagnostics/releases) · [Issues](https://github.com/gycrosskit/diagnostics/issues)：提供版本、平台及脱敏复现。

由 GY CrossKit 维护，采用 [Apache-2.0](LICENSE)。

## 0.2.0-rc.3 发布候选

历史候选及回归范围见[验证记录](VALIDATION.md#020-rc3-发布候选)。

## 0.2.0-rc.3 发布与远程验收

历史渠道与消费结果见[验证记录](VALIDATION.md#020-rc3-新版本真实远程验收)。

## 0.2.0-rc.4 本轮测试与远程验收

历史日期、校验值与渠道边界见[验证记录](VALIDATION.md#020-rc4-本轮测试与远程验收)。

### Android native crash 历史（0.2.0-rc.9）

显式准入后使用 `AndroidNativeCrashCollector(context, store, onReportStored)` 并调用 `start()`。
Android 11+ 从 `ApplicationExitInfo.REASON_CRASH_NATIVE` 导入退出元数据；Android 12+ 如系统仍保留 native tombstone，保存最多 192 KiB 的 **protobuf Base64 原文**，不解析为堆栈、不安装 signal handler、不自动上传。每次最多检查 16 条系统退出记录，报告继续受 `DiagnosticLimits` 限制；没有 trace 也保留元数据。

宿主应将 `DiagnosticStore` 放在私有 `noBackupFilesDir`（可用 `androidDiagnosticStore`），共享 Store 只能配一个 native collector；去重 marker 位于该 Store 专属目录，最多 64 个退出身份（时间、pid、进程名、原因），正常重启及报告确认删除后不重复导入。报告保存失败不记 marker；报告成功而 marker 落盘失败或两次写入间进程退出时，下次可能重复导入，保证优先保留诊断原文。

先 `collector.close()` 再关闭共享 Store；close 撤销落盘/通知门禁并中断单个后台 daemon，不等待无期限系统 trace I/O，迟到流会关闭并丢弃。调用方通知必须轻量；本能力不覆盖 Android 24..29，不承诺系统历史保留、实时投递或 native crash 全覆盖。
官方边界见 [ApplicationExitInfo](https://developer.android.com/reference/android/app/ApplicationExitInfo#getTraceInputStream())。
