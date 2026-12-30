# SOGF

<p align="center">
  <img src="docs/assets/mark.svg" alt="SOGF" width="72">
</p>

<p align="center">
  <a href="https://github.com/AllenDEricDAlexander/SOGF/actions/workflows/check.yml"><img src="https://img.shields.io/github/actions/workflow/status/AllenDEricDAlexander/SOGF/check.yml?branch=main&amp;label=CI" alt="CI 状态"></a>
  <img src="https://img.shields.io/badge/python-%3E%3D3.11-3776AB" alt="Python >= 3.11">
  <a href="LICENSE"><img src="https://img.shields.io/github/license/AllenDEricDAlexander/SOGF" alt="MIT 许可证"></a>
</p>

[English](README.md) | 简体中文

融合工商管理制度与精益防呆机制的多智能体治理套件（含五大技能、双格式角色编制与零依赖 P1 CLI）。

**SOGF（Silicon Organization & Governance Framework，硅基组织与治理框架）** 将现代工商管理与企业治理的核心制度——**科斯交易成本经济学**、**明茨伯格五种协调机制**、**法约尔管理幅度定律**、**委托-代理理论与不相容职务分离（SoD）**、**丰田精益生产（JIT、防呆法 Poka-Yoke、安灯拉绳 Andon）**、**平衡记分卡（BSC）**与**野中郁次 SECI 知识螺旋**——工程化为开箱即用的 AI Agent Skills、双格式 Subagent 角色定义以及零第三方依赖的确定性治理 CLI（`bin/sogf`）。

SOGF 面向在 **Antigravity (`agy`)**、**Claude Code**、**OpenAI Codex** 及兼容 `SKILL.md` 规范的开发工具中编排复杂工程任务的开发者与团队。本项目**不是**云端托管 SaaS 或重型 Python 智能体运行时框架，而是通过显式符号链接或原生插件机制直接挂载至你现有的 AI 编码工具中。

## 功能特性

- **科斯交易成本动态派单（`sogf-dispatch`）**：通过 `./bin/sogf dispatch` 对耦合度、上下文污染度、爆炸半径与并行分片度（`1`–`5`）进行量化核算，自动路由至 `monolith-jit`（Tier 1 垂直整合）、`sod-cell`（Tier 2 权责分离小组）或 `map-reduce-swarm`（Tier 3 分片特种部队），杜绝形式主义多智能体群聊带来的 Token 税。
- **物理级不相容职务分离（`Maker != Checker`）**：将拥有写权限的交付专员 `sogf-maker` 与只读侦察员 `sogf-scout`、独立核验官 `sogf-checker` 在工具权限层彻底分离（同时提供 `agents/*.md` 与 `agents/codex/*.toml` 双格式），并由 `./bin/sogf lint` 与 `./bin/sogf verify-handoff` 执行强校验。
- **丰田精益防呆与安灯停线（`Poka-Yoke` & `Andon Cord`）**：跨项目挂载安装（`./bin/sogf install`）默认处于只读预览模式，仅在传入 `--confirm` 时执行软链写入；强制并发写操作路径互不相交，并在连续 2 次修复失败时触发 `ANDON_BLOCKED` 拉绳停线。
- **零基上下文预算管理（`92.5%` 渐进式披露率）**：常驻组织宪章 `AGENTS.md` 严格控制在 `950` 估算 Token 以内（上限 `2,000`），`92.5%` 的技能规程与契约体积延迟至按需激活时加载，可通过 `./bin/sogf context-budget` 实时审计。
- **四维硅基 HR 平衡记分卡与 SECI 双环自进化**：在 `.sogf/ledger.jsonl` 中记录任务遥测，通过 `./bin/sogf scorecard` 核算一次验收通过率（`FPY`）、废动作率以及僵尸资产/PIP 调优告警，并由 `sogf-seci-evolution` 引导丰田 A3 根因复盘与制度沉淀。

## 项目状态

> [!IMPORTANT]
> SOGF 当前版本为 `v0.1.0`（Beta 阶段）。全部 5 个治理技能、5 个双格式硅基角色与 `bin/sogf` 的 8 项子命令均已在 Ubuntu 与 macOS CI 中通过自动化测试。在 `v1.0.0` 正式版前，工单（Work Order）与交接清单（Handoff Manifest）的 JSON 字段仍可能随 `0.x` 次版本演进。

## 目录

- [快速开始](#快速开始)
- [环境要求](#环境要求)
- [安装与挂载](#安装与挂载)
- [配置说明](#配置说明)
- [使用方法](#使用方法)
- [技能与角色编制](#技能与角色编制)
- [项目结构](#项目结构)
- [架构设计](#架构设计)
- [测试与验证](#测试与验证)
- [兼容性与已知限制](#兼容性与已知限制)
- [安全机制](#安全机制)
- [常见问题排查](#常见问题排查)
- [贡献指南](#贡献指南)
- [维护者](#维护者)
- [许可证](#许可证)

## 快速开始

### 前置条件

- Python `>= 3.11`（仅使用标准库，零 `pip` 第三方依赖）
- Git `>= 2.x`

### 1. 克隆仓库

```sh
git clone https://github.com/AllenDEricDAlexander/SOGF.git
cd SOGF
```

### 2. 校验编制规范与上下文预算

```sh
./bin/sogf lint --root .
```

预期输出（其中 `<repo-root>` 为你的本地仓库路径）：

```json
{
  "status": "PASS",
  "root": "<repo-root>",
  "skills_count": 5,
  "agents_md_count": 5,
  "agents_toml_count": 5,
  "issues": []
}
```

### 3. 运行科斯交易成本派单路由

```sh
./bin/sogf dispatch \
  --title "Refactor payment webhook signature verifier" \
  --coupling 2 \
  --pollution 4 \
  --blast-radius 5 \
  --parallelism 2
```

预期输出：

```json
{
  "title": "Refactor payment webhook signature verifier",
  "tier": "sod-cell",
  "coasean_economics": {
    "split_benefit": 10.5,
    "transaction_cost": 4.3,
    "delta_v": 6.2
  },
  "mintzberg_mechanism": "Segregation of Duties (Maker != Checker) + Standardization of Skills",
  "recommended_roles": [
    "sogf-orchestrator",
    "sogf-scout",
    "sogf-maker",
    "sogf-checker"
  ],
  "model_grades": {
    "orchestrator": "P4",
    "maker": "P3",
    "checker": "P3",
    "scout": "P2"
  },
  "span_of_control_cap": 5,
  "recommended_wip": 3
}
```

## 环境要求

| 依赖项 | 最低版本 | 推荐版本 | 说明 |
| --- | --- | --- | --- |
| Python | `3.11` | `3.12+` | 使用标准库 `tomllib` 校验 Codex `.toml` 定义，无需安装任何外部包 |
| Git | `2.x` | 最新稳定版 | 用于仓库克隆、变更审计与并行 Worktree 隔离 |
| AI 开发工具宿主 | 任意兼容 `SKILL.md` 工具 | Antigravity、Claude Code 或 Codex | 原生支持 `.agents/skills/`、`.claude/`、`.codex/agents/` 与 `plugin.json` |

## 安装与挂载

### 直接作为工作区打开

在 **Antigravity** 中直接打开 `SOGF` 仓库根目录，系统会自动加载 `AGENTS.md` 组织宪章，并通过 `.agents/skills.json` 自动发现全部 5 项治理技能。

### 挂载至其他业务项目工作区（两步式防呆软链安装）

通过 `preview -> confirm` 两步式防呆机制，将 SOGF 技能与角色软链挂载至任意目标工程目录（`/path/to/your-project`）：

```sh
# 第一步：预览软链计划（纯只读干跑，不会在磁盘写入任何文件）
./bin/sogf install --target /path/to/your-project --tools agy,claude,codex

# 第二步：确认 conflicts_count == 0 后执行挂载并记录回滚清单
./bin/sogf install --target /path/to/your-project --tools agy,claude,codex --confirm
```

如需从目标项目中完整卸载已挂载的 SOGF 软链：

```sh
./bin/sogf uninstall --target /path/to/your-project
./bin/sogf uninstall --target /path/to/your-project --confirm
```

## 配置说明

SOGF 无需后台常驻进程、网络端口或密钥环境变量。核心参数与运行阈值默认值如下：

| 参数 / 阈值项 | 默认值 | 是否必填 | 说明 |
| --- | --- | --- | --- |
| `--root` | 当前 SOGF 仓库根目录 | 否 | 包含 `AGENTS.md`、`skills/` 与 `agents/` 的根目录路径 |
| `--ledger` | `.sogf/ledger.jsonl` | 否 | `audit-log` 与 `scorecard` 使用的追加式审计台账路径（已加入 `.gitignore`） |
| `--tools` | `agy,claude,codex` | 否 | `install` 目标工具集合：映射至 `.agents/skills`、`.claude/{skills,agents}`、`.codex/agents` |
| `ALWAYS_ON_TOKEN_CAP` | `2000` tokens | 内置常量 | `lint` 与 `context-budget` 强制约束的 `AGENTS.md` 常驻上下文上限 |
| `max_rework_rounds` | `2` 轮 | 工单配置 | 触发 `ANDON_ESCALATE` 安灯停线升级前的最大返工轮数 |

## 使用方法

### 1. 签发 RACI 结构化工单并执行二道防线交接核验

```sh
# 为 Tier 2 权责分离任务生成标准工单 JSON
./bin/sogf dispatch \
  --title "Implement webhook signature verifier" \
  --coupling 2 --pollution 4 --blast-radius 5 --parallelism 2 \
  --emit-work-order .sogf/work-orders/WO-001.json

# 对示例交接清单执行二道防线 SoD 身份分离、路径越界与防桩代码校验
./bin/sogf verify-handoff \
  --work-order examples/sample-work-order.json \
  --handoff examples/sample-handoff.json
```

### 2. 审计上下文预算并输出四维硅基平衡记分卡

```sh
# 核算常驻宪章开销与技能渐进式披露率
./bin/sogf context-budget --root .

# 基于示例台账计算一次通过率（FPY）、各拓扑平均 Token 与 PIP 调优告警
./bin/sogf scorecard --ledger examples/sample-ledger.jsonl --root .
```

### 3. 生成或启动 HTML 可观测控制台

```sh
# 聚合工作区各项目的 .sogf/ledger.jsonl 并刷新离线自包含页面 dashboard/index.html
./bin/sogf dashboard

# 启动本机 127.0.0.1 实时可观测服务（支持页面内一键重扫项目台账）
./bin/sogf dashboard --serve --open
```

## 技能与角色编制

### 五大治理技能（`skills/`）

| 技能名称 | 管理学理论来源 | 运行时职责 |
| --- | --- | --- |
| `sogf-dispatch` | 科斯交易成本、明茨伯格、法约尔、RACI | 路由 Tier 1/2/3 组织拓扑，约束管理幅度（`WIP <= 5`），签发强类型工单 |
| `sogf-lean-ops` | 泰勒科学管理与丰田生产方式（TPS） | 执行 JIT 按需上下文加载、并发写路径隔离、Poka-Yoke 两步门禁与安灯停线 |
| `sogf-internal-control` | 委托-代理理论与 IIA 内控三道防线 | 强制 `Maker != Checker` 权责分离，针对 5 类奖励黑客（偷工减料）向量独立审校 |
| `sogf-srm-finops` | HR 职级体系（`P1`–`P4`）与平衡记分卡 | 审计零基上下文预算、一次验收通过率（`FPY`）、僵尸技能识别与 PIP 告警 |
| `sogf-seci-evolution` | 野中郁次 SECI 螺旋与阿吉里斯双环学习 | 通过 5-Whys 丰田 A3 复盘将返工教训沉淀为 `P1` CLI 检查项或 `SKILL.md` 补丁 |

### 五大硅基岗位智能体（`agents/*.md` 与 `agents/codex/*.toml`）

| 角色名称 | RACI 定位 | 职级 | 写操作权限 | 岗位职责边界 |
| --- | --- | --- | --- | --- |
| `sogf-orchestrator` | `Accountable (A)` | `P4` | 仅工单与编排产物 | 科斯路由裁决、签发工单、WIP 并发管控、安灯冲突仲裁与最终交付签字 |
| `sogf-scout` | `Consulted (C)` | `P2/P3` | **严格只读** | 吸收海量代码/文档检索噪声，返回 `<= 80` 行带精确 `file:line` 引用的情报简报 |
| `sogf-maker` | `Responsible (R)` | `P3` | **受限（`allowed_paths`）** | 按领域 SOP 执行单一工单，完成一道防线自测并提交结构化交接清单 |
| `sogf-checker` | `Verifier (Gate)` | `P3/P4` | **只读 + 测试运行** | 独立上下文冷审校（无源码编辑工具），复现 DoD 测试并签发 `APPROVED` / `REWORK` / `ANDON` |
| `sogf-auditor` | `三道防线审计 & OD` | `P3/P4` | 审计台账与 A3 提案 | 凭证合规扫描、四维平衡记分卡核算、上下文 FinOps 审计与 SECI 双环制度进化 |

## 项目结构

```text
.
├── AGENTS.md                  # 第一层：常驻硅基组织宪章（< 1,000 估算 Token）
├── plugin.json                # Antigravity 原生插件清单
├── .agents/skills.json        # 工作区技能自动发现配置
├── bin/sogf                   # P1 零依赖 Python >= 3.11 确定性治理 CLI
├── dashboard/                 # 零依赖单文件 HTML 治理可观测台（template.html 与 index.html）
├── skills/                    # 5 个模块化治理技能包及 references/ 契约规范
├── agents/                    # 5 个 Markdown 角色定义（*.md）与 Codex TOML 镜像（codex/*.toml）
├── examples/                  # 可直接运行的工单、交接清单与审计台账示例
├── tests/test_sogf_cli.py     # 覆盖 CLI、SoD 门禁、预算核算与防呆安装的单元测试套件
└── docs/architecture.md       # 工商管理理论到多智能体架构的深度映射文档
```

## 架构设计

```mermaid
flowchart LR
    Request["复杂任务输入"] --> Dispatch["sogf-dispatch (bin/sogf dispatch)"]
    Dispatch -->|"Tier 1: Delta_V <= 0"| Mono["单智能体 + JIT SKILL.md"]
    Dispatch -->|"Tier 2/3: Delta_V > 0 或高风险"| Scout["sogf-scout (只读情报简报)"]
    Scout --> Maker["sogf-maker (受限路径执行)"]
    Maker --> Gate["sogf-checker + bin/sogf verify-handoff"]
    Gate -->|"APPROVED"| Audit["bin/sogf audit-log & scorecard"]
    Gate -->|"REWORK (<= 2) / ANDON"| Dispatch
```

完整的五层治理架构、科斯交易成本数学模型与碳基/硅基反模式对比请参阅 [docs/architecture.md](docs/architecture.md)。

## 测试与验证

在仓库根目录运行全量规范检查、上下文预算审计与单元测试套件：

```sh
./bin/sogf lint --root .
./bin/sogf context-budget --root .
python3 -m unittest discover -s tests -v
```

## 兼容性与已知限制

| 宿主工具 / 运行时 | 支持的资产类型 | 接入方式 |
| --- | --- | --- |
| Antigravity (`agy`) | `AGENTS.md`、`skills/*`、`agents/*.md`、`plugin.json` | 原生 `.agents/skills.json`、`plugin.json` 或 `./bin/sogf install --tools agy` |
| Claude Code | `skills/*`、`agents/*.md` | `./bin/sogf install --tools claude --confirm`（挂载至 `.claude/skills/` 与 `.claude/agents/`） |
| OpenAI Codex | `AGENTS.md`、`skills/*`、`agents/codex/*.toml` | `./bin/sogf install --tools codex --confirm`（挂载至 `.agents/skills/` 与 `.codex/agents/`） |
| 其他 `SKILL.md` 兼容工具 | `skills/*/SKILL.md` | 标准 `.agents/skills/` 符号链接挂载 |

**已知限制**：
- **Windows 符号链接权限**：在 Windows 上执行 `./bin/sogf install --confirm` 需开启“开发者模式”或具备创建符号链接的系统账户权限。
- **宿主工具权限隔离差异**：`agents/*.md` 中的 `tools` 白名单在支持子智能体工具级裁剪的宿主（如 Antigravity 与 Claude Code）中提供原生物理隔离；在不区分角色工具权限的宿主中，由 `./bin/sogf verify-handoff` 作为二道防线提供确定性补偿校验。

## 安全机制

请勿在公开 Issue 中披露安全漏洞。私有上报渠道（GitHub Security Advisories）及治理安全边界说明请参阅 [SECURITY.md](SECURITY.md)。

## 常见问题排查

### 报错 `ModuleNotFoundError: No module named 'tomllib'`

- **原因**：当前 `python3` 指向 Python `3.10` 或更早版本（`tomllib` 自 Python `3.11` 起进入标准库）。
- **解决**：运行 `python3 --version` 检查版本，改用 Python `3.11+` 执行（例如 `python3.12 ./bin/sogf lint`）。

### 执行 `./bin/sogf install --confirm` 返回 `ABORTED_ON_CONFLICT`

- **原因**：目标项目目录中已存在同名普通文件或指向其他源路径的符号链接。
- **解决**：先不带 `--confirm` 运行 `./bin/sogf install --target <dir>` 查看 `"action": "conflict"` 条目，手动备份或清理冲突路径后再附加 `--confirm` 重试。

### 执行 `./bin/sogf lint` 报错 `SoD violation`

- **原因**：在 `agents/sogf-scout.md` 或 `agents/sogf-checker.md` 的 `tools` 列表中误加了 `write_file` 或 `edit_file`。
- **解决**：从只读侦察员和独立核验官角色中移除写文件工具，保持不相容职务分离。

## 贡献指南

欢迎提交 Issue 与 Pull Request。提交前请阅读 [CONTRIBUTING.md](CONTRIBUTING.md) 了解权责分离约束、上下文预算上限与 CI 必检命令；版本演进记录请参阅 [CHANGELOG.md](CHANGELOG.md)。

## 维护者

- [@AllenDEricDAlexander](https://github.com/AllenDEricDAlexander)

## 许可证

本项目基于 [MIT License](LICENSE) 开源。
