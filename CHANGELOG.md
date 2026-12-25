# 更新记录

## 1.0.10 （Harmony API 14 配对候选）

- Core、Bugly 和 Umeng 的最低系统版本降至 HarmonyOS 5.0.2（API 14），目标保持 API 22。归档校验同时检查包声明和模块的最低版本 `50002014`、目标版本 `60002022`。
- 两个适配包精确依赖同版 Core。Maven `1.0.10` 仅用于同源配对构建和校验，厂商依赖和 iOS 渠道不变。

## 1.0.9 （Harmony API20 配对候选，尚未发布）

- Core/Bugly/Umeng 三个 HAR 同版 `1.0.9`，Bugly/Umeng 精确依赖同版 Core；compatible 降至 API20（6.0.0），target 保持 API22（6.0.2）。
- 受管发布要求 Maven `1.0.9` 与 `har-1.0.9` Tag 同 SHA；本轮 Maven 仅配对构建/校验，不上传 Maven。已占用的 `1.0.8` 不重定向；iOS Pods/SPM 保持 `1.0.7`。
- 固定 Bugly `0.7.2`、Common `1.2.0`、analytics `1.2.12`、APM `1.5.0`，不升级厂商 SDK 或改变隐私与生命周期。
- 归档同时验证 OHPM compatible API20 与生成模块 min `60000020` / target `60002022`；SDK、远程精确消费与设备验收另行记录。

## 1.0.8

- Maven/KMP 的 `prepareBatch()` 返回可选批次来源，区分本次冻结、同实例复用和未知。批次选择、文件、上传确认和删除合同沿用原策略。
- iOS Git Pods / Swift Package 和 Harmony 私仓 HAR 沿用 `1.0.7`。

## 1.0.7 （全渠道统一候选）

- 统一 Maven、四个 iOS Git Pods / Swift Package 和三个私仓 HAR 为 `1.0.7`，Bugly/Umeng 精确依赖同版 Core；保留旧 Tag、制品、摘要和记录。
- 沿用既有 iOS 构建配置及 Python 3.5 发布入口修复，生产功能、厂商 SDK、Renderer 基线与隐私合同不变。
- 本地验证通过后先独立发布 Maven 并匿名核验三份 GitHub 资产，再首次验证 JitPack，随后发布同版私仓 HAR 和 iOS；候选当前未发布。

## 1.0.6 （全渠道统一候选）

- 修复 JitPack 既有 Python 3.5 环境的发布回执 UTF-8 JSON 解码与路径兼容；身份、重复字段、摘要和归档逃逸校验保持严格，生产功能与依赖不变。
- Maven、四个 iOS Git Pods / Swift Package 与三个 HAR 准备统一为 `1.0.6`，同步独立消费默认值；Bugly/Umeng adapter 精确依赖 Core `1.0.6`。
- 保留 `1.0.5` 的 Tag、GitHub Maven 资产及发布记录；该版本仍有旧 JitPack `tagNotFound`，不删除缓存或覆盖旧版。
- 本轮更新版本声明、文档及本地 iOS 构建配置（编译目标 iOS 15、静态 framework 联编），生产功能、厂商 SDK、Renderer 基线及隐私合同不变；新 Tag、发布和远程消费尚未执行。

## 1.0.5（全渠道统一候选）

- Maven、四个 iOS Git Pods / Swift Package 与三个 HAR 准备统一为 `1.0.5`，同步独立消费默认值；HAR adapter 精确依赖同版 Core。
- 已发布 root `1.0.4` 内的 Pod 元数据仍为 `1.0.1`，沿用现行数字 tag / Pod 同版合同必须使用新版本，不覆盖历史标签、归档或摘要。
- 生产功能、原生 API、厂商 SDK 和隐私合同不变；候选尚未发布，构建及各渠道精确消费分别验收。

## 1.0.4 （Maven / 三 HAR 候选）

- 修复 KMP 网络采集 URL 策略：宿主提供的 `redactUrl` 接收完整原始 URL 并替代默认脱敏；未提供时保留默认脱敏，输出边界与异常保护不变。
- 三个 HAR 与 Maven `1.0.4` 配套发行，Bugly/Umeng 精确依赖 Core `1.0.4`；原生 API 和供应商 SDK 版本不变。
- 四个 iOS 原生 Pods 保持 `1.0.1`；历史标签和制品保留，构建、发布及精确消费另行验收。

## 1.0.3 （Maven / 三 HAR 候选）

- 补齐 Core、Bugly、Umeng 包内当前版本更新记录，修复 OHPM 缺少当前版本 CHANGELOG 的拒绝。
- Maven 与三个 HAR 同为 `1.0.3`，Bugly/Umeng 精确依赖 Core `1.0.3`；延续 Kuikly 回调清理与宿主可选 Renderer 范围，API 和隐私合同不变。
- 四个 iOS 原生 Pods 保持 `1.0.1`；新版本不覆盖旧制品。构建、公开消费、审核与 Registry 安装分别验收，当前尚未发布。

## 1.0.2（Maven / 三 HAR）

- Kuikly sender 持有回调资格并覆盖同步完成、取消和 dispose 清理；保留 core、存储与隐私合同。
- Maven 全部既有 publications 与 Core/Bugly/Umeng HAR 同为 `1.0.2`；两个 HAR adapter 精确依赖 Core `1.0.2`。Renderer 范围由宿主选型，构建基线保持 2.29.1。
- 四个 iOS 原生 Pods 保留 `1.0.1`；Maven/HAR 状态以精确 Release/Registry 及消费收据为准，不覆盖旧标签、摘要或验收记录。

## 1.0.1 - 2026-10-25

- 为本轮最新 dev 配套候选使用新版本，保留既有 1.0.0 标签和制品摘要；源码验证、制品生产与公开消费重新执行，当前尚未发布。

## 1.0.0（未发布候选）

- Maven、四个 Git Pods、三个 HAR 及 Gradle consumer 默认版本对齐 `1.0.0`；HAR 适配器精确依赖同版 core。
- 基于当前远端 main `8f209be3068f3431f5e2f4c0998c10ee3e5d55fd`，保留 rc.19 / rc.20 的全部源码、许可、厂商版本及隐私合同。
- 构建、回归、归档与发布消费以 Jenkins 为迁移目标，待本轮实跑；历史验收不代算 1.0.0 发布或设备验收。

## 0.2.0-rc.10（预发布）

- Android ANR 按事件时间保留最新10份，过旧输入不替换新报告；补真实文件回归。
- CI 分离源码、main轻量门禁和精确Release消费者；Swift原生采集仍沿用0.2.0-rc.1。

## 0.2.0-rc.5（预发布）

- OHOS可选通知模块增加真实Curl transport与RFC2104 HMAC，复用已有SHA-256，维持API12基线。
- 响应限制按16KiB字节执行，errcode拒绝字符串；读取拒绝负快照大小。
- core/通知JVM、Android、iOS定向测试及OHOS/staging最终消费通过；14模块归档与源码SHA核对通过。
- 新不可变标签/Release/JitPack和干净远程消费分别核验，设备递送未验；详见[完整审查](docs/完整审查.md)。
