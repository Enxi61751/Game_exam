# Game Exam · gex_game

本分支收录六组游戏接入，共 **13 个套件，92 个去重任务**。下表只统计扩展任务。PuzzleJAX 的两个套件共用同一个 Not Snake 关卡。任务数量表示评测配置，不能用来推断模型成绩。

## 仓库结构

| 项目 | 工作区和代码入口 | 套件 | 去重任务 |
| --- | --- | --- | ---: |
| LLM4CardGame | [Cards-NMMO · 单手](gex/Cards-NMMO/game_first_exam/tasks/llm4cardgame/README.md) · [多局](gex/Cards-NMMO/game_first_exam/tasks/llm4cardgame-match/README.md) | `llm4cardgame`、`llm4cardgame-paper` | 17 |
| Neural MMO | [Cards-NMMO · 2.0.2](gex/Cards-NMMO/game_first_exam/tasks/nmmo/README.md) · [2.1.2 小游戏](gex/Cards-NMMO/game_first_exam/tasks/nmmo-minigames/README.md) | `nmmo`、`nmmo-minigames` | 14 |
| AgenticSTS | [AgenticSTS](gex/AgenticSTS/game_first_exam/benchmarks/agenticsts/README.md) | [五种条件](gex/AgenticSTS/configs/game_suites)，各 10 个任务 | 50 |
| 英雄联盟 | [LOLPlay](gex/LOLPlay/game_first_exam/benchmarks/lolplay/README.md) | `lolplay`，凯特琳 30 补刀、赛恩 2000 最大生命值 | 2 |
| 售货机经营 | [Vending-Bench](gex/Vending-Bench/game_first_exam/benchmarks/vending_bench/README.md) | `vending-bench`，经营 30 个模拟日 | 1 |
| PuzzleScript 解谜 | [PuzzleJAX](gex/PuzzleJAX/game_first_exam/benchmarks/puzzlejax/README.md) | `puzzlejax`、`puzzlejax-six` | 8 |

根目录保留主线框架和 Harbor 0.31.0 的运行方式。六组接入沿用 Harbor 0.23.0。卡牌和 Neural MMO 共用同一版运行时，其余四组分别保留各自的配置、镜像摘要和任务目录。这样可以复现接入时的依赖组合，避免改写主线的网络隔离和工具镜像。

`gex/<工作区>/` 只保存相对仓库历史提交 [7998e10](https://github.com/NJUAgent/Game_exam/commit/7998e10f62811de00a0145ab90480a254a3fc827) 新增或修改的文件。[prepare.py](gex/prepare.py) 在独立目录展开基线并应用所选工作区。展开后的常用路径如下。

| 路径 | 用途 |
| --- | --- |
| `configs/game_benchmarks.toml` 和 `configs/game_suites/` | 注册实例校验器、声明套件与任务 |
| `game_first_exam/benchmarks/<game>/` | 原生适配器、动作和观测、指标规则、上游版本及许可 |
| `game_first_exam/tasks/<game>/<task>/` | 题面、资源、容器定义、参考解和独立验证器 |
| `game_first_exam/runtime/` 和 `shared/connection/` | 游戏客户端、通信、预算与评分 |
| `game_first_exam/images/` 和 `images/monitor/` | 绑定源文件、镜像版本和资源监测 |
| `scripts/`、`ci_checks/` 和 `game_first_exam/tests/` | 任务发现、启动、报告、静态检查与回归测试 |

## 展开并检查一个接入项目

使用 Linux、Python 3.12 和包含基线提交的完整 Git 克隆。浅克隆可先执行 `git fetch --unshallow`。在仓库根目录运行以下命令，输出位置须为仓库外的新目录。

```bash
python3.12 gex/prepare.py PuzzleJAX ../gex-puzzle
cd ../gex-puzzle
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -e . PyYAML
python scripts/efe.py run --game-suite puzzlejax-six --standard --list
python ci_checks/check-games.py
```

切换工作区时将 `PuzzleJAX` 换成 `Cards-NMMO`、`AgenticSTS`、`LOLPlay` 或 `Vending-Bench`，并换一个新目录。LOLPlay 使用 `--realtime`，其余套件使用 `--standard`。列表检查不调用模型。运行完整任务还需要 Docker、Compose v2、原生依赖和相应的 Harbor Agent 配置。旧版任务的网络与文件访问策略请在运行前单独核对。

### 版本来源与运行边界

- 源码来自本机工作副本、AgenticSTS 备份及固定版本的上游源码。AgenticSTS 使用 2026-12-09 的项目备份。本次未能核对服务器后续修改。PuzzleJAX、Vending-Bench 和 LOLPlay 由接入脚本、适配器及固定任务数据恢复。
- AgenticSTS 需要合法安装的 Slay the Spire 2、兼容 Mod、独立的初始化状态和受信任的控制服务。LOLPlay 需要已登录的独占 Windows 游戏桌面及外部上游代码。请先阅读各自接入说明。商业游戏、凭据、个人存档和对局日志均由运行方单独管理。
- Vending-Bench 的框架时间上限为 4 小时。PuzzleJAX 使用 ASCII 观测，两个套件均以首关为单位。不同游戏的原生指标、不同观测条件和参考解覆盖程度应分别报告。

---

## 主线框架使用指南

Game Exam 用 [Harbor](https://github.com/laude-institute/harbor) 运行游戏评测。选择任务与 Agent 后，Harbor 启动容器、执行任务并收集结果。游戏保留原生环境和评分，公共框架负责题面分发、资源限制、记录核对和汇总。

主线框架的发布范围为 **5 个 Benchmark、8 个套件、44 道去重任务**。套件可以重叠，任务数包含不同的关卡、种子和运行设置。

| Benchmark | 任务数 | 评测内容 |
| --- | ---: | --- |
| MiniGrid | 18 | 网格导航、钥匙与门、动态障碍 |
| Crafter | 4 | 生存与制作，包含 1 道实时任务 |
| TextWorld | 9 | 文字冒险、收集与烹饪 |
| Baba Is AI | 2 | 移动文字块改变规则 |
| MiniHack | 11 | 房间导航、迷宫与解谜，包含 1 道特权任务 |

### 跑通第一局

准备 Python 3.12、Git、Docker 和 Compose v2。建议使用支持按摘要加载本地镜像的 containerd 镜像存储。首次构建需要联网。以下命令在仓库根目录运行，使用参考程序 Oracle，无需模型密钥。

```bash
git clone https://github.com/NJUAgent/Game_exam.git
cd Game_exam
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
harbor --version
harbor run --game-suite minihack --standard --family room --list
```

确认版本为 `0.31.0`，列表应只显示 `minihack-room-i01-standard`。启动这一局并核对结果。

```bash
harbor run --game-suite minihack --standard --family room \
  -c configs/harbor/oracle.json --plugin game_harbor:GameRecords \
  --jobs-dir jobs --job-name room-oracle -y
python ci_checks/check-smoke-result.py jobs/room-oracle
```

预期参考程序用 **4 步拿到 100 分**。重新运行请换一个作业名。报告在 `jobs/room-oracle/game-report/REPORT.md`，本局录像在试次目录的 `artifacts/data/replay.mp4`。保留整个作业目录和 `jobs/prepared/`，便于复核。

### 换任务或 Agent

```bash
# 查看全部标准任务
harbor run --all --standard --list

# 查看 Room 分发给文本 Agent 的说明，不调用模型
harbor run --game-suite minihack --standard --family room \
  -c configs/harbor/direct-llm.json --show-instruction

# 列出特权和实时任务
harbor run --game-suite minihack --privileged --list
harbor run --game-suite crafter --realtime --list
```

- **执行方式**由任务声明。标准任务通过受限接口操作游戏。特权 Room 允许本地检查环境并提交动作序列。实时 Crafter 会在接受首个计划后持续推进。不同条件分开报告。
- **Agent** 通过 Harbor 选择。可将 Oracle 配置换成 [DeepSeek Harness、Codex 或 Claude Code 等配置](configs/harbor/README.md)。真实模型需要提供相应凭据，可能产生费用。直接文本 Agent 已绑定标准 Room。视觉和屏幕操作接口提供开发模板，本版没有对应的可运行题目。
- **网络与资源**默认使用受限网络。镜像在首局前准备，游戏服务和评分器全程离线。Agent 执行时可访问必要的内部服务和至多一个获准的模型 API 主机。设置 `RCB_LIMITS_ENFORCE=1` 启用额外资源限制。实际生效情况以试次记录为准。详见[运行与隔离](docs/protocol/running.md)。

### 开发与验证

[公共架构与接入流程](docs/game_framework.md) · [任务说明模板](docs/templates/game-standard/README.md) · [套件清单](configs/game_suites/) · [本地验证](docs/VALIDATION.md)

```bash
python ci_checks/check-games.py
python game_first_exam/tests/test_game_harbor.py
```

本项目沿用 [Embodied First Exam](https://github.com/mll-lab-nu/embodied-first-exam) 的任务组织和评测流程。框架使用 [MIT 许可证](LICENSE)，上游环境及依赖的来源见 [UPSTREAM.md](UPSTREAM.md)。
