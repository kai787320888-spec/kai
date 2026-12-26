# 蓝牙低功耗通信组件库

本专题面向 iOS 离线手机间文字交换、组网、中继和锁屏恢复。版本：2026-12-26。不是产品，不能把代码可下载、样例可编译或模拟测试当成真实无线验收。

## 技术分层

- **连接层**：扫描与广播、GATT 双角色、连接重建、写入/通知流控、系统后台状态恢复。优先 BLESwift、Bluejay、原生 Core Bluetooth，GATT 作底层参考。
- **组网层**：消息 ID、限跳、去重、转发、断点续传和丢失补齐。优先 Bitchat、法荷航 BleMesh，Berkanan 适合短报文对照；Knit 只做 GPL 隔离试验。
- **测试层**：原生真机发现、连接、送达与电量；仿真只能测协议逻辑。双设备完全熄屏时的新发现不应承诺固定刷新。

## 固定版本与许可

| 编号 | 上游（固定提交） | 核心能力 | 许可与使用边界 | 状态 |
|---|---|---|---|---|
| TECH-007 | [permissionlesstech/bitchat](https://github.com/permissionlesstech/bitchat/tree/18cfe41e06418dd5aec1818c29a17c765a8dd5de) | 纯 BLE 自动发现、GATT 双角色、限跳去重、接力、流控 | Unlicense；独立蓝牙栈与中继参考；原应用还含互联网传输，不能整套接入 | 原始源码快照已保存；未运行 |
| TECH-008 | [airfranceklm/ble-mesh](https://archive.softwareheritage.org/browse/revision/77414732c6f95b4b1c67250e992e923dbc3f2475/) | 分包、会话隔离、双角色连接、历史同步和中继 | MIT（原始 MIT_LICENSE 已核验并随源码保留）；2019-11-21；原 GitHub 不可用，Software Heritage 恢复全部 20 文件，Git 树 SHA-1 与原始目录完全一致；编译及真机待验 | 完整原始源码已恢复 |
| TECH-009 | [getknit/knit-ios](https://github.com/getknit/knit-ios/tree/dd3fa71c6f16a1cd1a36a4f9d53390ff296a4758) | 跨 iOS/Android 纯蓝牙组网与已有连接后台维持 | GPL-3.0；GPL-3.0：隔离评估；已上架但双熄屏新发现不可靠 | 原始源码快照已保存；未运行 |
| TECH-010 | [saken03/MeshNetIOS](https://github.com/saken03/MeshNetIOS/tree/4acfc0279041ba526797ca7170b13578fd1bfbbf) | 距离向量式跨设备路由，自动发现、转发 | unclassified；未找到明确许可，只记录出处，不复制代码 | 许可未确认，仅来源记录 |
| TECH-011 | [steamclock/bluejay](https://github.com/steamclock/bluejay/tree/cf394b91af0e6029be8c85f3812440797b3812d6) | Swift BLE 连接、读写队列、后台状态恢复 | MIT；MIT；单连接框架，非多人 Mesh | 原始源码快照已保存；未运行 |
| TECH-012 | [zssz/BerkananSDK](https://github.com/zssz/BerkananSDK/tree/7bcbad726aa451e09860a0a9ae77414ded9a0f4f) | 无配对消息广播、TTL 去重、多跳 | MIT；MIT；每条最多512字节，无内置加密、回执、存储转发；双后台发现受限 | 原始源码快照已保存；未运行 |
| TECH-013 | [kylebrowning/BLESwift](https://github.com/kylebrowning/BLESwift/tree/a0c10bac3d5b54a48215684c6006046055c2db94) | Swift 6.2 async/await、GATT 双角色、恢复、模拟测试 | Apache-2.0；Apache-2.0；底层传输非多跳协议，依赖版本需确认 | 原始源码快照已保存；未运行 |
| TECH-014 | [chrisballinger/AirShare](https://github.com/chrisballinger/AirShare/tree/b830af36ee6438bb481b4cc327a516e6595336aa) | BLE/Wi-Fi P2P 会话抽象及发现 | GPL-3.0；根许可证识别可能与 README 单文件 MPL 声明冲突；仅隔离参考，勿混入闭源 | 原始源码快照已保存；未运行 |
| TECH-015 | [chrisballinger/BLEMeshChat](https://github.com/chrisballinger/BLEMeshChat/tree/5f01ea9be2ca792192fb366f4c031a7eb33708de) | 早期离线 Mesh、延迟容忍和存储转发思路 | GPL-3.0；GPL-3.0；Objective-C 老项目，协议成熟度与真机未核验 | 原始源码快照已保存；未运行 |
| TECH-016 | [thomsmed/ble-chat-ios](https://github.com/thomsmed/ble-chat-ios/tree/11b352cdb67e1ea65667dfdb0a129c4bb9d7da03) | SwiftUI BLE 主机/访客连接、GATT 服务及扫描 | MIT；MIT，双机通信示例；非完整 Mesh | 原始源码快照已保存；未运行 |
| TECH-017 | [fwcd/distributed-chat](https://github.com/fwcd/distributed-chat/tree/14c51e5d9f19c68fdbff3c2e013ce4fb34fe3302) | 传输无关消息模型与 BLE/仿真分层 | GPL-3.0；GPL-3.0；仅隔离研究 | 原始源码快照已保存；未运行 |
| TECH-018 | [JacobStarheim/mesh-chat](https://github.com/JacobStarheim/mesh-chat/tree/e4a91ab1b75dac30f03b9f8085d1d5818e2182b2) | 七跳限跳去重、签名、公用频道、缓存补发 | unclassified；无明确许可证，链接参考；作者说明双后台很难发现 | 许可未确认，仅来源记录 |
| TECH-019 | [trancee/bitchat-mesh](https://github.com/trancee/bitchat-mesh/tree/408fb824eca67903e652d191425a64c3016c9b98) | 拆出的 Bitchat iOS/Android BLE 核心组件与测试 | Unlicense；Unlicense；非独立于 Bitchat 的第三种底层协议，仍需核实依赖 | 原始源码快照已保存；未运行 |
| TECH-020 | [PureSwift/GATT](https://github.com/PureSwift/GATT/tree/658cee277f66dc5f461a9d060adaed9570f3962a) | CoreBluetooth 双角色 GATT 抽象，跨平台协议层 | MIT；MIT；不是手机间完整 Mesh | 原始源码快照已保存；未运行 |
| TECH-021 | [upwan8152/NoxRail](https://github.com/upwan8152/NoxRail/tree/530c9b46b477c17032c79a141d79b9f661243010) | 纯 BLE 多跳路由、端对端加密示例 | unclassified；无明确许可证，链接参考；作者说明后台中继不可靠 | 许可未确认，仅来源记录 |
| TECH-022 | [bridgefy/sdk-ios](https://github.com/bridgefy/sdk-ios/tree/8fbff224354765edeb5c59c90cf0503d59a4044c) | 商业 BLE Mesh SDK，含 iOS 26 Live Activity 方案 | 商业 SDK；未核实开源再分发许可；需要 SDK 授权/密钥；不复制二进制或宣称永久免费；不作为纯开源组件 | 仅文档候选 |

[manifest.json](manifest.json) 保存完整固定提交、原始归档 SHA-256、文件与许可证清单。对已获得的原始归档，可用 [fetch_sources.py](fetch_sources.py) 重新获取并验证。这里的 [source-extracts](source-extracts/) 保存若干许可允许的上游原始关键源码与原许可证，不是可直接单独编译的 Swift 模块；必要的同版本依赖应从固定上游获取。未核实许可的仓库不分发源码；GPL 仅独立研究，未经许可不混入闭源应用。商业 SDK 只记来源。法荷航原始源码（包括 13 个 Swift 文件、MIT 许可证、README、Xcode 工程和 podspec）已完整恢复，见 [原始目录](source-extracts/airfranceklm-ble-mesh-7741473/)。Git 树 SHA-1：`9a2fc363adde4657c8bdbe371c1d8db052810e31`，与档案中的根树完全一致。源码原样保存；任何兼容性改动须在产品适配层另行记录。2026-12-26：独立 iOS 适配版完成签名编译，历史差分、最小 MTU 分包、分片重组/畸形输入 3 项协议单测通过，2 项 Release UI 测试通过。未完成实机无线验证。

## 真机验收建议

1. 同版本、同设备、同房间，在飞行模式下确认仅开启蓝牙，Wi-Fi/蜂窝关闭。用合成消息测试，先记录两台机型和系统版本。
2. 双前台、单侧锁屏、双侧已连接后熄屏、双侧未连接先熄屏再靠近分别测 20 次。记录发现、连接、握手、首次送达、完整收齐时间与超时。区分锁屏过程中已收到和解锁后补齐。
3. 3 台设备中继，确保首尾不能直接发现；检查重复、丢失和本地历史一致性。连续运行2小时检查重连和耗电。
4. 通过上述测试后才可对具体条件宣称性能；不可承诺强制定时唤醒或关机通信。

Apple 官方资料：[Core Bluetooth 后台处理](https://developer.apple.com/library/archive/documentation/NetworkingInternetWeb/Conceptual/CoreBluetooth_concepts/CoreBluetoothBackgroundProcessingForIOSApps/PerformingTasksWhileYourAppIsInTheBackground.html)、[双机后台发现限制](https://developer.apple.com/forums/thread/690196)、[iOS 26 Live Activity 与真正黑屏的差异](https://developer.apple.com/forums/thread/815189)、[官方双设备传输示例](https://developer.apple.com/documentation/corebluetooth/transferring-data-between-bluetooth-low-energy-devices)。

**状态：** 本次已核对公开源代码的准确版本和许可文件，未新增物理蓝牙实测。不要把上游声明、项目 Star 数或者模拟器结果混同真机表现。
