# 更新记录

## 1.0.10 （Harmony API 14 配对候选）

- Core、Bugly 和 Umeng 的最低系统版本降至 HarmonyOS 5.0.2（API 14），目标保持 API 22。归档校验同时检查包声明和模块的最低版本 `50002014`、目标版本 `60002022`。
- 两个适配包精确依赖同版 Core。Maven `1.0.10` 仅用于同源配对构建和校验，厂商依赖和 iOS 渠道不变。

## 1.0.9 （Harmony API20 配对候选，尚未发布）

- Core/Bugly/Umeng 三个 HAR 同版 `1.0.9`，Bugly/Umeng 精确依赖同版 Core；compatible 降至 API20（6.0.0），target 保持 API22（6.0.2）。
- 受管发布要求 Maven `1.0.9` 与 `har-1.0.9` Tag 同 SHA；本轮 Maven 仅配对构建/校验，不上传 Maven。已占用的 `1.0.8` 不重定向；iOS Pods/SPM 保持 `1.0.7`。
- 固定 Bugly `0.7.2`、Common `1.2.0`、analytics `1.2.12`、APM `1.5.0`，不升级厂商 SDK 或改变隐私与生命周期。
- 归档同时验证 OHPM compatible API20 与生成模块 min `60000020` / target `60002022`；SDK、远程精确消费与设备验收另行记录。

## 1.0.7 （全渠道统一候选）

- 统一 Maven、四个 iOS Git Pods / Swift Package 和三个私仓 HAR 为 `1.0.7`，Bugly/Umeng 精确依赖同版 Core；保留旧 Tag、制品、摘要和记录。
- 沿用既有 iOS 构建配置及 Python 3.5 发布入口修复，生产功能、厂商 SDK、Renderer 基线与隐私合同不变。
- 本地验证通过后先独立发布 Maven 并匿名核验三份 GitHub 资产，再首次验证 JitPack，随后发布同版私仓 HAR 和 iOS；候选当前未发布。

## 1.0.6 （全渠道统一候选）

- Maven、四个 iOS Git Pods / Swift Package 与三个 HAR 准备统一为 `1.0.6`，同步独立消费默认值；Bugly/Umeng adapter 精确依赖 Core `1.0.6`。
- 保留 `1.0.5` 的 Tag、GitHub Maven 资产及发布记录；该版本仍有旧 JitPack `tagNotFound`，不删除缓存或覆盖旧版。
- 本轮更新版本声明、文档及本地 iOS 构建配置（编译目标 iOS 15、静态 framework 联编），生产功能、厂商 SDK、Renderer 基线及隐私合同不变；新 Tag、发布和远程消费尚未执行。

## 1.0.5 （全渠道统一候选）

- Maven、四个 iOS Git Pods / Swift Package 与三个 HAR 准备统一为 `1.0.5`，同步独立消费默认值；HAR adapter 精确依赖同版 Core。
- 已发布 root `1.0.4` 内的 Pod 元数据仍为 `1.0.1`，沿用现行数字 tag / Pod 同版合同必须使用新版本，不覆盖历史标签、归档或摘要。
- 生产功能、原生 API、厂商 SDK 和隐私合同不变；候选尚未发布，构建及各渠道精确消费分别验收。

## 1.0.4 （Maven / 三 HAR 候选）

- 与 Maven `1.0.4` 配套发行，原生 API 和供应商 SDK 版本不变。
- 三个 HAR 同为 `1.0.4`，Bugly/Umeng 精确依赖 Core `1.0.4`；历史标签和制品保留，构建、发布及精确消费另行验收。

## 1.0.3 （Maven / 三 HAR 候选）

- 补齐 Core、Bugly、Umeng 包内当前版本更新记录，修复 OHPM 缺少当前版本 CHANGELOG 的拒绝。
- Maven 与三个 HAR 同为 `1.0.3`，Bugly/Umeng 精确依赖 Core `1.0.3`；延续 Kuikly 回调清理与宿主可选 Renderer 范围，API 和隐私合同不变。
- 四个 iOS 原生 Pods 保持 `1.0.1`；新版本不覆盖旧制品。构建、公开消费、审核与 Registry 安装分别验收，当前尚未发布。

## 1.0.1 - 2026-10-25

- 为本轮最新 dev 配套候选使用新版本，保留既有 1.0.0 标签和制品摘要；源码验证、制品生产与公开消费重新执行，当前尚未发布。

## 1.0.0（未发布候选）

- 与 Maven / iOS Git Pods 统一正式候选版本；沿用 rc.20 的许可文本、API、厂商依赖和隐私边界。
- 真实 HAR 构建、Registry 发布与消费待 Jenkins 分别验收，历史结果不代算。

## 0.2.0-rc.20

- 将仓库原 Apache-2.0 LICENSE 文本纳入真实 HAR，补齐 OHPM 开源包检查。
- Maven / iOS 保持 rc.19；本版仅修正 HAR 许可打包，API、供应商依赖与授权行为不变。

## 0.2.0-rc.19

- 固定 analytics `1.2.12`，通过 Common 公共入口注册 `InternalPlugin + ApmPlugin`，避免 `analytics.preInit` 自动附带的 `SourcePlugin`。
- 沿用 Runtime 隐私准入和进程单次初始化；授权须覆盖性能监控与启动/会话统计，补齐拒绝、重复调用及失败回归。
- 补充数据用途、资源前提和 ANR 验收边界；不覆盖已发布 rc.16 HAR，也不改业务宿主或后台。
- 使用 HarmonyOS 6.0.2 / API22 SDK 构建，工程 target/model 与真实工具链对齐。

## 0.2.0-rc.16

- 补齐官方 OHPM 发布说明，沿用同版本已验证的 HarmonyOS 纯 ArkTS 实现。
- 保持公开 API、依赖版本和运行时行为不变。
