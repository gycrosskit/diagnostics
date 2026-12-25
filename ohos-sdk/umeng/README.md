# @gycrosskit/diagnostics-umeng

当前包候选版本为 `1.0.10`，尚未发布；Harmony 仅使用受信私 OHPM，安装前由宿主将 `@gycrosskit` scope 配置到私仓。发布及精确安装状态以对应 Release/Registry 收据为准，历史 rc.20 记录保留。

提供可选的友盟诊断适配器，依赖同版本 diagnostics-core。

**rc.19 源码包含 InternalPlugin 接入修复；旧 rc.16 不含该修复。** 安装前核验 Registry 中的精确版本；未上架时仅按 Release 摘要消费 HAR，不能把提交审核当成上架。

```bash
ohpm install @gycrosskit/diagnostics-umeng@1.0.10
```

由宿主显式选择供应商并传入配置，组件不依赖业务宿主。安装库不代表已完成设备、供应商服务或上报验收。

纯 ArkTS 实现，不打包额外的 Kotlin runtime。接入与能力说明见 https://github.com/gycrosskit/diagnostics 。

许可证：Apache-2.0。

## 初始化与隐私同意

rc.19 固定 Common `1.2.0` / analytics `1.2.12` / APM `1.5.0`，在 `core.Uma.bindContext` 中只注册 `InternalPlugin + ApmPlugin`，再等待 `core.Uma.agree()`。不用会自动加入 `SourcePlugin` 的 `analytics.preInit`。

宿主通过 `DiagnosticSdkRuntime.initialize`（Kuikly 使用同一 Runtime 的 Module）调用；不要直接调用适配器绕过门禁。`privacyGranted=true` 必须表示用户已同意实际性能监控及启动/会话统计用途，旧的纯崩溃授权不能自动沿用。未同意或配置不符时 Runtime 不创建插件，同配置页面重接共享进程初始化，失败不自动重试。

InternalPlugin 会发送启动/会话统计及身份、应用上下文，并非无统计的 UMID 初始化器。SDK 清单和隐私政策须披露这项用途及实际字段；`disableOAID=true` 不关闭 AAID、ODID、UMID 或会话统计。组件不请求 OAID 权限，关闭调试日志、卡顿 HiLog 和剩余磁盘采样；不提供鸿蒙远程日志回捞或独立性能接口。初始化后的撤回不具备组件级停采保证，不能把再次传入 `false` 当成卸载已注册观察器。

Common `1.2.0` 仍要求应用资源 `rawfile/umconfig.json` 存在，可仅为 `{}`，AppKey/channel 继续从私有参数传入。完整接入、披露事项与撤回边界见[可选诊断 SDK](https://github.com/gycrosskit/diagnostics/blob/main/docs/可选诊断SDK.md#鸿蒙-common-与-anr)。

## ANR 与验收边界

2026-10-21 查询[Common 官方 Registry](https://ohpm.openharmony.cn/ohpm/@umeng/common)最新为 `1.2.0`，没有 `1.2.2`；后台 ANR“Common ≥1.2.2”提示与公开版本冲突。独立包使用上述三包组合已取得真实 native/ANR 入库及包名筛选证据，该独立包证据与 rc.19 的公开消费、业务宿主验收分别记录。

`enableJSCatch=false` 不关闭 APP_FREEZE watcher。插件/worker 异步初始化、系统故障附件、远端开关和采样均影响递送；`agree()` 返回及 HTTP200 都不等于后台入库。APM-only 保留旧 UMID 后能入库，不证明首次安装身份、比率分母或告警可靠，不作为正式无统计方案。

构建候选最低兼容 HarmonyOS API14（5.0.2），`compatibleSdkVersion` 为 `5.0.2(14)`，`targetSdkVersion` 保持 `6.0.2(22)`；真实编译工具版本与源码摘要见对应 Release 的 HAR provenance。

Core/Bugly/Umeng 三个 HAR 同版、同 SHA 配对发布；Maven `1.0.10` 仅配对构建/校验，本轮不上传 Maven，也不发布 iOS Pods/SPM。产物最低版本与精确消费须另验，声明不代替真机或厂商后台验收。
