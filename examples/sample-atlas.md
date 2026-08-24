# 示例账本（虚构目录）

> 文档性质：形状示例，不是真实代码编目。
> 来源：`examples/sample-src/`（假设有 3 个文件）

## 人话总图

打开进程 → 读内存 → 按规格写入 → 关闭时还原。

## 文件一览

| 层 | 文件 | 职责 |
| --- | --- | --- |
| 读写 | `editor.rs` | 按地址读字节、写字节 |
| 规格 | `plan.rs` | 把脚本文本读成安装规格 |
| 安装 | `inject.rs` | 按规格写入，记下原字节 |

## 逐文件

### `plan.rs`

公开类型：`ScriptPlan { strategy, blockers }`

| 函数 | 行 | 人话 |
| --- | --- | --- |
| `plan_script(text) -> ScriptPlan` | 12 | 只出规格，不写进程 |

### `inject.rs`

公开类型：`Patch { site, original_bytes }`

| 函数 | 行 | 人话 |
| --- | --- | --- |
| `install(pid, plan) -> Patch` | 40 | 写入并保存原字节 |
| `remove(pid, patch)` | 88 | 按原字节还原 |

## 一条功能怎么穿过

`plan_script` 得到规格 → `install` 写入 → 关闭走 `remove`。

## 本轮没做

没有评价该不该把 `plan.rs` 搬进另一个仓库。
