# Cataloging Code Atlas

把一个代码目录扫成**可长期对照的地图**：一张能点开的架构图，加上每个脚本的职责、公开类型、字段、方法和函数。

它是给 Agent 用的 Cursor Skill，也是一份可以单独安装、单独演进的小产品。扫完之前不谈移植。

## 解决什么问题

读陌生目录时，Agent 很容易做三件错事：

1. 先猜「核心文件」，其余以后再补  
2. 边读边写「该把哪一段搬过来」  
3. 只留下层名，没有字段和函数行号  

结果是地图不完整，后面的结论靠聊天记忆。本产品把流程钉死：**先全量编目，再封板，最后才允许另开任务谈进去。**

## 你得到什么

| 交付 | 是什么 |
| --- | --- |
| 可点总图 | 单页 HTML。按层摆文件卡片，点开看职责和公开 API |
| 逐文件账本 | Markdown。每个公开类型有字段，每个公开函数有行号和人话 |
| 一条主路径 | 用一件真实功能把文件串起来，说明谁规划、谁安装、谁不写进程 |

示例形状见 [examples/sample-atlas.md](examples/sample-atlas.md)。

## 安装

把本仓库放到 Cursor 能读到的 skills 目录：

```text
# 当前项目
.cursor/skills/cataloging-code-atlas/SKILL.md

# 或本机所有项目
~/.cursor/skills/cataloging-code-atlas/SKILL.md
```

目录里至少要有 `SKILL.md`。装好后，对 Agent 说：

> 先不要谈移植。把这个目录扫完，出架构图和每个脚本的作用、属性、方法、函数，做长线参考。

## 怎么跑

1. 列出目标目录全部实现文件  
2. 按目录切成最多 10 组，并行只读探查  
3. 对账：清单减回报必须为空  
4. 写出 HTML 总图 + Markdown 账本  
5. 封板。用户没点头之前，不写移植、不改实现  

子 Agent 只允许交职责、类型字段、函数签名和行号。禁止评价该不该搬。

## 不是什么

- 不是宿主项目的产品总架构图  
- 不是自动移植器  
- 不是「抽样几个重要文件」的摘要  

外部或参考实现画进独立的 `ref-*.md` / `ref-*.html`。宿主自己那张总图保持唯一。

## 仓库结构

```text
SKILL.md                 Agent 执行合同
README.md                产品说明
LICENSE                  MIT
scripts/                 结构测试
examples/sample-atlas.md 账本形状示例
```

## 验证

```text
python scripts/test_skill_structure.py
```

检查 frontmatter、必需要节、硬规则还在。

## 许可

MIT。见 [LICENSE](LICENSE)。
