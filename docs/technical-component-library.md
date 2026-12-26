# 个人技术组件库

版本：V1.3<br>
建立日期：2026年12月15日  
用途：收集、评估和复用优秀开源技术，为未来开发原创 App 提供技术储备。

## 一、组件分类

| 分类 | 收集的核心能力 |
|---|---|
| 图像处理 | 图片编辑、画质增强、格式转换、照片分析 |
| 视频处理 | 视频剪辑、画面增强、目标跟踪 |
| AI 技术 | 图像识别、语音识别、本地模型推理 |
| 文件管理 | 文件搜索、分类、压缩、格式转换 |
| 数据处理 | 数据分析、信息提取、自动化 |
| 游戏开发 | 3D 渲染、物理模拟、角色控制、寻路 |
| 手机功能 | 相机、定位、传感器、离线存储、蓝牙离线通信与组网 |
| 用户界面 | 动画、交互组件、图表、页面布局 |
| 设计与审美 | 艺术方向、版式、字体、配色、动效与设计质检（见独立分类） |

## 二、组件登记表

[闪卡组件源码、固定版本与测试说明](../components/flashcards/) · 各项验证范围见下表。

每发现一个值得研究的 GitHub 项目，就建立一条记录：

| 字段 | 记录内容 |
|---|---|
| 组件编号 | TECH-001、TECH-002…… |
| 项目名称 | GitHub 项目名称 |
| 源代码地址 | 原始仓库链接 |
| 核心能力 | 这个技术能解决什么问题 |
| 技术类型 | 算法、引擎、开发库或完整框架 |
| 支持平台 | Windows、macOS、iOS 等 |
| iPhone 适配 | 可直接使用、需要移植或无法实现 |
| 开源许可证 | MIT、Apache、GPL 等具体许可 |
| 复用方式 | 直接集成、修改适配或参考原理 |
| 验证状态 | 待分析、已分析、已测试、可复用 |
| 应用方向 | 未来适合开发哪些 App |

### TECH-001 · DeepTutor

- **状态：** 候选，未通过 iPhone 真机验证；不计入已验证组件。
- **上游：** [HKUDS/DeepTutor](https://github.com/HKUDS/DeepTutor)；初次评估版本 [v1.7.7](https://github.com/HKUDS/DeepTutor/releases/tag/v1.7.7)。
- **核心能力：** 文档解析、知识库检索、基于原文的问答与出处定位。
- **类型与平台：** 学习框架，提供 Web、桌面和 CLI。iPhone 方案优先参考检索和引用设计，用原生方式实现；不假定桌面服务可直接移植。
- **许可：** 上游仓库 [Apache-2.0](https://github.com/HKUDS/DeepTutor/blob/main/LICENSE)；若复用具体代码，须再核对固定版本的声明、依赖及模型许可。本登记不复制上游代码。
- **验证标准：** 提前导入有文字层的 PDF，在 iPhone 飞行模式且 Wi-Fi 关闭时重新打开 App，提出新问题；有依据时返回可点开的原文页码，无依据时明确说明。联网增强单独验证。

### TECH-002 至 TECH-006 · 记忆闪卡

| 编号 | 上游或来源 | 核心能力及复用方式 | 平台及验证 |
|---|---|---|---|
| TECH-002 | [ts-fsrs](https://github.com/open-spaced-repetition/ts-fsrs) 和 [词光](https://github.com/designfuchen/word-atlas) · MIT | 引入调度算法，提取状态序列化与四档复习预览 | TypeScript，Node 测试通过 |
| TECH-003 | [swift-fsrs](https://github.com/open-spaced-repetition/swift-fsrs) · MIT | Swift 包集成 FSRS-6，供原生学习应用使用 | macOS 测试通过，iOS 真机待测 |
| TECH-004 | [True Recall](https://github.com/pieralukasz/true-recall) · MIT | 提取文本挖空解析器，按编号批量生成背诵卡 | TypeScript，Node 测试通过 |
| TECH-005 | [Recall](https://github.com/Madlezz/Recall) · MIT | 提取连续学习统计、宽限和配对积分规则 | TypeScript，Node 测试通过 |
| TECH-006 | [独立实现](../components/flashcards/src/occlusion.ts) | 图片矩形归一化与逐项揭晓，供课本遮挡练习使用 | TypeScript，Node 测试通过，界面待接入 |

TypeScript 模块在 iPhone 上需接入 Web 容器或移植。尚未验证小红书运行环境。具体来源、许可和用法见[组件说明](../components/flashcards/README.md)。

### TECH-007 至 TECH-022 · 蓝牙低功耗、设备发现与 Mesh

[蓝牙通信组件库（固定提交、许可、源码摘选及恢复脚本）](../components/bluetooth/README.md)

| 编号 | 项目 | 核心能力与验证状态 |
|---|---|---|
| TECH-007 | [permissionlesstech/bitchat](https://github.com/permissionlesstech/bitchat/tree/18cfe41e06418dd5aec1818c29a17c765a8dd5de) | 纯 BLE 自动发现、GATT 双角色、限跳去重、接力、流控；原始源码快照已保存；未运行 |
| TECH-008 | [airfranceklm/ble-mesh](https://archive.softwareheritage.org/browse/revision/77414732c6f95b4b1c67250e992e923dbc3f2475/) | 分包、会话隔离、双角色连接、历史同步和中继；原始20个文件完整恢复，Git 树哈希一致；独立适配版编译、3 项协议单测、2 项 Release UI 测试通过；未真机验证 |
| TECH-009 | [getknit/knit-ios](https://github.com/getknit/knit-ios/tree/dd3fa71c6f16a1cd1a36a4f9d53390ff296a4758) | 跨 iOS/Android 纯蓝牙组网与已有连接后台维持；原始源码快照已保存；未运行 |
| TECH-010 | [saken03/MeshNetIOS](https://github.com/saken03/MeshNetIOS/tree/4acfc0279041ba526797ca7170b13578fd1bfbbf) | 距离向量式跨设备路由，自动发现、转发；许可未确认，仅来源记录 |
| TECH-011 | [steamclock/bluejay](https://github.com/steamclock/bluejay/tree/cf394b91af0e6029be8c85f3812440797b3812d6) | Swift BLE 连接、读写队列、后台状态恢复；原始源码快照已保存；未运行 |
| TECH-012 | [zssz/BerkananSDK](https://github.com/zssz/BerkananSDK/tree/7bcbad726aa451e09860a0a9ae77414ded9a0f4f) | 无配对消息广播、TTL 去重、多跳；原始源码快照已保存；未运行 |
| TECH-013 | [kylebrowning/BLESwift](https://github.com/kylebrowning/BLESwift/tree/a0c10bac3d5b54a48215684c6006046055c2db94) | Swift 6.2 async/await、GATT 双角色、恢复、模拟测试；原始源码快照已保存；未运行 |
| TECH-014 | [chrisballinger/AirShare](https://github.com/chrisballinger/AirShare/tree/b830af36ee6438bb481b4cc327a516e6595336aa) | BLE/Wi-Fi P2P 会话抽象及发现；原始源码快照已保存；未运行 |
| TECH-015 | [chrisballinger/BLEMeshChat](https://github.com/chrisballinger/BLEMeshChat/tree/5f01ea9be2ca792192fb366f4c031a7eb33708de) | 早期离线 Mesh、延迟容忍和存储转发思路；原始源码快照已保存；未运行 |
| TECH-016 | [thomsmed/ble-chat-ios](https://github.com/thomsmed/ble-chat-ios/tree/11b352cdb67e1ea65667dfdb0a129c4bb9d7da03) | SwiftUI BLE 主机/访客连接、GATT 服务及扫描；原始源码快照已保存；未运行 |
| TECH-017 | [fwcd/distributed-chat](https://github.com/fwcd/distributed-chat/tree/14c51e5d9f19c68fdbff3c2e013ce4fb34fe3302) | 传输无关消息模型与 BLE/仿真分层；原始源码快照已保存；未运行 |
| TECH-018 | [JacobStarheim/mesh-chat](https://github.com/JacobStarheim/mesh-chat/tree/e4a91ab1b75dac30f03b9f8085d1d5818e2182b2) | 七跳限跳去重、签名、公用频道、缓存补发；许可未确认，仅来源记录 |
| TECH-019 | [trancee/bitchat-mesh](https://github.com/trancee/bitchat-mesh/tree/408fb824eca67903e652d191425a64c3016c9b98) | 拆出的 Bitchat iOS/Android BLE 核心组件与测试；原始源码快照已保存；未运行 |
| TECH-020 | [PureSwift/GATT](https://github.com/PureSwift/GATT/tree/658cee277f66dc5f461a9d060adaed9570f3962a) | CoreBluetooth 双角色 GATT 抽象，跨平台协议层；原始源码快照已保存；未运行 |
| TECH-021 | [upwan8152/NoxRail](https://github.com/upwan8152/NoxRail/tree/530c9b46b477c17032c79a141d79b9f661243010) | 纯 BLE 多跳路由、端对端加密示例；许可未确认，仅来源记录 |
| TECH-022 | [bridgefy/sdk-ios](https://github.com/bridgefy/sdk-ios/tree/8fbff224354765edeb5c59c90cf0503d59a4044c) | 商业 BLE Mesh SDK，含 iOS 26 Live Activity 方案；仅文档候选 |

本次保存具备许可文件的 11 套原始 GitHub 源码归档，法荷航 2019 年原始提交另从公共软件档案完整恢复 20 个文件，原 Git 树哈希一致。8 个许可允许的来源已收录关键或完整源码与原许可证。未检验新代码的真机锁屏或多跳表现；禁止把已收录当成已验证。GPL、许可不明及商业 SDK 与可复用组件隔离。

### 设计与审美 · 候选技能与参考资源

以下是设计方法和参考工具，不计入已验证的技术组件。收录仅为公开链接与独立总结，尚未验证具体安装版本及许可；实际集成前检查上游许可、依赖和版本。

| 编号 | 项目 | 适用环节 | 状态 |
|---|---|---|---|
| DESIGN-001 | [Anthropic frontend-design](https://github.com/anthropics/skills/tree/main/skills/frontend-design) | 定义适合产品的视觉方向与信息层级，避免模板化 | 候选 |
| DESIGN-002 | [Taste Skill](https://github.com/Leonxlnx/taste-skill) | 艺术指导、参考图、排版与浏览器效果检查 | 候选 |
| DESIGN-003 | [Impeccable](https://github.com/pbakaus/impeccable) | 设计批评、可用性审核、识别常见 AI 设计问题 | 候选 |
| DESIGN-004 | [Jakub Krehel Skills](https://github.com/jakubkrehel/skills) | 细修字距、字体层级、布局、图标、动效与交互反馈 | 候选 |
| DESIGN-005 | [Awesome DESIGN.md](https://github.com/VoltAgent/awesome-design-md) | 研究成熟产品的视觉规范，按需求选取参考而不是照搬 | 候选 |

**共用工作流程：** 先读项目自身的 DESIGN.md 与用户目标 → 确定视觉方向、版式和信息优先级 → 实现 → 截图检查关键屏幕和不同设备尺寸 → 独立批评并修正 → 验证交互、可访问性和视觉一致性。避免无意义的渐变、装饰卡片、胶囊、重复的图标和标题标签；并非一律禁止，而是要求每项设计为实际用途服务。

**验收：** 用同一产品功能和内容比较改前、改后截图；检查信息是否易找、真实操作是否顺畅、字体与间距是否一致、是否有明确的产品特征。只在实际测试后登记适用平台、版本和结论；不能把已收录当作已安装。

## 三、收录原则

1. **功能优先**：重点保存真正有价值的核心能力，而不是软件外观。
2. **可复用优先**：优先考虑能够服务多个原创项目的技术。
3. **合法使用**：检查开源许可证、依赖条件和商业使用限制。
4. **验证后使用**：未经实际测试的技术不得标记为已验证。

## 四、长期开发流程

发现优秀项目 → 分析核心技术 → 评估许可证与兼容性 → 提取或重新实现 → 测试验证 → 纳入组件库 → 用于原创产品

## 五、版本记录

**V1.3 — 2026年12月26日**

- 新增蓝牙通信 16 项固定版本与许可档案、关键源码摘选及可复现下载脚本；无新增真机验收结果。

**V1.2 — 2026年12月23日**

- 新增「设计与审美」分类与 5 项候选资源，保留原有技术组件和验证状态。

**V1.1 — 2026年12月19日**

- 新增 5 项闪卡组件。Node 通过 7 项测试，macOS Swift 通过 1 项测试。

**V1.0 — 2026年12月15日**

- 建立组件分类。
- 建立统一登记标准。
- 确定功能优先的收录原则。
- 当前候选：1（DeepTutor）；已验证组件：0。
