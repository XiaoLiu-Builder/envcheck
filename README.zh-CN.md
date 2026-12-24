<div align="center">

# envcheck

**保持 `.env` 与 `.env.example` 一致：缺失、多余、占位符和重复键检查。**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.11%2B-blue.svg)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Cross%20Platform-lightgrey.svg)](#)
[![Status](https://img.shields.io/badge/status-MVP-orange.svg)](#roadmap)

[English](./README.md) · [简体中文](./README.zh-CN.md)

</div>

## 为什么需要

项目通常附带 `.env.example`，让新成员知道要配置哪些变量，但两个文件会随时间漂移：必需变量没复制过来、`.env` 里留着示例没列出的键、值仍是 `your_api_key` 这类占位符，或键重复、某行格式损坏。队友克隆仓库后会直接撞到运行时报错，而不是先看到一份清晰的配置清单。

**envcheck** 解析两份文件并做差异比对：`.env` 缺失的键、仅存在于 `.env` 的多余键、占位符或空值、重复键和坏行。它兼容 `export ` 前缀、引号值和注释，可在发现问题时返回非零退出码，从而接入 CI。纯标准库，离线、私有。

## 功能一览

```text
$ envcheck
Issues: 3
  Missing in .env: PAYMENT_WEBHOOK_SECRET
  Extra in .env: LEGACY_DEBUG
  Placeholder / empty: API_KEY, DATABASE_URL
```

- **缺失键** — `.env.example` 中有、`.env` 中缺失的变量。
- **多余键** — `.env` 中有、示例文件未记录的变量。
- **占位符 / 空值** — 值为空或仍是占位符：`your_…`、`changeme`、`xxx`、`<…>`、`todo`、`fixme`、`***`。
- **重复键** — 环境文件中同一键声明了多次。
- **坏行** — 没有 `=` 或键为空的条目。
- **宽松解析** — 支持 `export KEY=VALUE`、单/双引号和 `#` 注释。
- **友好退出码** — `--fail-on-issue` 发现问题时退出码为 `1`；支持 `--json` 和 `--out` 输出报告。
- **离线私有** — 本地运行，仅标准库。

## 快速开始

> 需要 Python 3.11+。

### 从源码安装

```bash
git clone https://github.com/XiaoLiu-Builder/envcheck.git
cd envcheck
pip install -e .
```

### 免安装运行

```bash
set PYTHONPATH=src
python -m envcheck
```

## 命令说明

| 命令 | 作用 |
|---|---|
| `envcheck` | 在当前目录比对 `.env` 与 `.env.example`。 |
| `envcheck --env .env --example .env.example` | 指定环境文件与示例文件路径。 |
| `envcheck --json` | 输出 JSON 报告。 |
| `envcheck --out report.txt` | 将报告写入文件。 |
| `envcheck --fail-on-issue` | 发现问题时退出码为 `1`。 |

## 报告字段

| 字段 | 含义 |
|---|---|
| `missing_in_env` | 示例中有、`.env` 中缺失 |
| `extra_in_env` | `.env` 中有、示例中缺失 |
| `placeholder_or_empty` | 空值或占位符 |
| `duplicates` | 键声明了多次 |
| `bad_lines` | 缺少 `=` 的格式损坏条目 |

## 路线图

- [ ] 依据示例文件给出建议值
- [ ] 类型 / 前缀校验（URL、端口、布尔值）
- [ ] 变量间插值与交叉引用检查
- [ ] 仅在 `.env` 中存在的键忽略清单
- [ ] Git 钩子与 pre-commit 接入示例

## 参与贡献

欢迎提交 Issue 和 PR。请优先保持标准库优先原则：引入新的硬依赖需要充分理由。

## 许可证

[MIT](./LICENSE)
