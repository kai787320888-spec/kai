# 闪卡组件

在本目录使用 Node 22.23.5 运行 `npm ci --ignore-scripts && npm test`。Swift 版在 native 目录运行 `swift test`。首次安装需要联网获取锁定的依赖。复习和制卡计算在本地完成。

## 使用方式

```ts
import { review, preview, Rating } from "./src/srs.ts";
import { parseClozeTemplate } from "./src/cloze-parser.service.ts";

const cards = parseClozeTemplate("床前{{c1::明月}}光，疑是地上{{c2::霜}}");
const now = Date.now();
const intervals = preview(undefined, now);
const state = review(undefined, Rating.Good, now);
const saved = JSON.stringify(state);
```

为每个笔记 ID 与 clozeIndex 的组合保存独立状态。下次把解析后的 saved 传给 review 的首个参数，时间传实际评分时刻。due 是毫秒时间戳，intervals 是毫秒间隔。挖空结果可能含标记，展示外部内容时需转义或过滤 HTML。

图片卡用 region(id, box, image) 将拖动矩形转换成 0 到 1 的相对坐标。image 为图片实际显示区域，排除留白。每个 id 对应一张卡，用 masks(regions, id, revealed, hideOthers) 取得待遮挡列表。调用方负责绘制、存图及处理重叠。

连续学习沿用 Recall 的本地零时和 24 小时差值，夏令时切换时可能断签。Swift 示例见 [测试](native/Tests/KaiReviewTests/ReviewTests.swift)，仅覆盖调度，不互通两端存档。

## 上游与改动

下列源码采用 MIT，保留 [许可和版权声明](licenses/)。复制模块或分发时一并保留对应声明。xp-rules 删除了依赖原项目的等级表转出。其余三个文件保留原逻辑。

- [Madlezz/Recall · streak.ts](https://github.com/Madlezz/Recall/blob/9e1b5131bfbfe61aa3183edc0ac90dda66d13ac7/src/lib/streak.ts)
- [Madlezz/Recall · xp-rules.ts](https://github.com/Madlezz/Recall/blob/9e1b5131bfbfe61aa3183edc0ac90dda66d13ac7/src/lib/xp-rules.ts)
- [pieralukasz/true-recall · cloze-parser.service.ts](https://github.com/pieralukasz/true-recall/blob/61fd290f8e4bdb56a7dacbc5eeee6747c00ec246/packages/core/src/flashcard/parsing/cloze-parser.service.ts)
- [designfuchen/word-atlas · srs.ts](https://github.com/designfuchen/word-atlas/blob/a921543afba6b9600030f85617ef0a11c6f4ac55/src/store/srs.ts)

复习引擎通过包管理器固定版本引入，仓库保存调用代码及锁文件。

- [ts-fsrs 5.4.2](https://www.npmjs.com/package/ts-fsrs/v/5.4.2)
- [swift-fsrs](https://github.com/open-spaced-repetition/swift-fsrs/tree/74cb02977ba94dd505aa2a13149238b5f5d48a1b)

occlusion.ts 为独立实现。未引入词库、插画、录音、Obsidian 界面、Anki 或 Amgi 源码。
