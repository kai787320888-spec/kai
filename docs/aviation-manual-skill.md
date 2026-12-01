# 航空手册查证与图解 Skill

面向中文航空手册学习和查证的可移植Agent Skill。支持资料选择、构型核对、逐页引用、原始PDF截图和有依据的图解。

## 安装

将 `skills/aviation-manual` 整个目录复制到支持Agent Skills的工具目录。例如Codex项目级目录 `.agents/skills/aviation-manual/`，或Claude Code项目级目录 `.claude/skills/aviation-manual/`。不同客户端的发现/加载方式可能不同；必要时重新打开会话，并明确要求使用本技能。

## 配置资料库

本仓库只发布原创工作流程和工具，**不包含航空手册PDF、正文索引、公司资料或会话个人记录**。需要自行准备有权使用的资料库，结构如下：

```
flight-library/
  README.md
  CATALOG.md
  catalog.json
  pages.sqlite3
  originals/...
  notes/KNOWN_FINDINGS.md  # 可选，私有
```

设置 `FLIGHT_LIBRARY_ROOT` 为资料库路径，默认 `/workspace/flight-library`。已有的“飞行资料库备份”解压后即可使用。检索工具的完整命令见 SKILL.md。

依赖：Python 3；仅导出PDF图片时需要PyMuPDF。原始PDF、版本生效性、构型完整性由资料库提供，不由技能凭空生成。技能与PDF必须分别备份；安装技能不等于已导入手册或永久记住资料。

## 索引接口

`catalog.json` 为数组，每项含 `doc_id`、`part`（普通单本为null）、`pdf`（相对资料库路径）、`sha256`。SQLite的`pages`表字段为 `doc_id TEXT, part INTEGER, pdf_page INTEGER, original_page INTEGER, section TEXT, text TEXT`。页码1起算。`pdf`应指向资料库内的文件。

## 示例

“根据我的FCOM解释BLEED页压力和温度的测量位置，给出章节和页码。”

“截取氧气系统原图，分开说明不同构型。”

“对比这些手册对此场景的说明，查不到的门槛请明确标为未查实。”

本技能用于资料辅助与学习，不能证明文档是当前生效的受控版本。

默认回答顺序：**先用最简单的话讲懂 → 列明手册出处 → 主动附原文截图**。内部先查证，再按此顺序回答。
