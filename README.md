# 定投指示器

> 基于估值分析的智能指数投资决策工具

[![Python Version](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/downloads/release/python-3130/)
[![Code style: ruff](https://img.shields.io/badge/code%20style-ruff-000000.svg)](https://github.com/astral-sh/ruff)

## 📖 项目简介

定投指示器是一个量化投资辅助工具，通过分析股票指数的市盈率(PE)和市净率(PB)等估值指标，帮助投资者做出更明智的定投决策。

### 核心理念

- **低估定投**：在指数被低估时持续定投，积累廉价筹码
- **估值适中停止**：在指数估值回归合理水平时停止定投
- **高估清仓**：在指数被高估时分批卖出，锁定利润

## ✨ 功能特性

- 🔍 **实时数据获取**：通过 Tushare API 获取最新的指数估值数据
- 📊 **多维度分析**：同时分析市盈率(PE)和市净率(PB)两个核心指标
- 📈 **可视化展示**：生成直观的趋势图，标注估值区域
- 🤖 **智能决策建议**：基于估值百分位自动给出投资建议
- 📅 **交易日历**：自动处理中国股市的交易日和节假日
- 📝 **完整日志**：记录分析过程，便于回溯和调试

## 🎯 投资策略

工具采用基于历史百分位的估值策略：

```
估值百分位 = (当前值 - 历史最低值) / (历史最高值 - 历史最低值)

投资决策规则：
├── PE 和 PB 的最大百分位 < 40%  →  可以定投
├── PE 和 PB 的最大百分位 < 80%  →  停止定投
└── PE 和 PB 的最大百分位 ≥ 80%  →  开始清仓
```

### 估值区域说明

| 百分位范围 | 估值水平 | 投资建议 | 颜色标识 |
|----------|---------|---------|---------|
| 0% - 20% | 极度低估 | 大额定投 | 红色背景 |
| 20% - 40% | 低估 | 定期定投 | 橙色背景 |
| 40% - 60% | 合理估值 | 停止定投 | 绿色背景 |
| 60% - 80% | 偏高 | 观望 | 蓝色背景 |
| 80% - 100% | 高估 | 分批清仓 | 紫色背景 |

## 🚀 快速开始

### 环境要求

- Python 3.13+
- [uv](https://github.com/astral-sh/uv) (推荐的包管理器)

### 安装步骤

1. **克隆项目**

```bash
git clone <repository-url>
cd investment
```

2. **安装依赖**

```bash
# 使用 uv 安装（推荐）
uv sync

# 或使用 pip
pip install -r requirements.txt
```

3. **配置环境变量**

```bash
# 复制配置模板
cp .env.example .env

# 编辑 .env 文件，填入你的 Tushare API Key
# TUSHARE_APIKEY=your_api_key_here
```

> 💡 **获取 Tushare API Key**：访问 [Tushare 官网](https://tushare.pro/register) 注册并获取 API Token

4. **运行程序**

```bash
# 方式一：作为 Python 脚本运行
python main.py

# 方式二：在支持 Jupyter 的 IDE 中以 notebook 形式运行
# main.py 包含了 Jupyter magic 命令（# %%）
```

## ⚙️ 配置说明

在 `.env` 文件中可以配置以下参数：

```bash
# 必需配置
TUSHARE_APIKEY=your_api_key_here          # Tushare API 密钥

# 可选配置
EXPORT_DIR=export                          # 导出目录（默认：export）
TARGET_LIST=["中证1000", "中证500", "沪深300", "国证2000", "国证1000", "创业板50"]
                                           # 分析的指数列表

N=1095                                     # 历史数据天数（默认：1095 天 = 3 年）
END_DATE=                                  # 分析结束日期（默认：今天）
```

## 📁 项目结构

```
investment/
├── src/
│   ├── setting/              # 配置管理模块
│   │   ├── setting.py        # 应用配置（基于 pydantic-settings）
│   │   ├── logger.py         # 日志系统（彩色控制台 + JSON 文件）
│   │   └── __init__.py
│   ├── utils/                # 工具函数模块
│   │   ├── calculate.py      # 估值百分位计算
│   │   ├── date.py           # 日期处理（中国交易日）
│   │   └── plot.py           # 可视化绘图
│   └── workflow/             # 业务逻辑模块
│       └── workflow.py       # 主要分析流程
├── export/                   # 导出目录（图表存放处）
├── logs/                     # 日志目录
├── main.py                   # 主程序入口（支持 Jupyter）
├── .env                      # 环境变量配置（不提交到版本控制）
├── .env.example              # 环境变量示例
├── pyproject.toml            # 项目配置和依赖管理
└── README.md                 # 项目说明文档
```

## 💻 使用示例

### 基本使用

```python
# main.py 中的核心代码
from src.workflow.workflow import analysis_index

# 分析单个指数
analysis_index(
    ts_code="000300.SH",      # 沪深300指数代码
    name="沪深300",
    N=1095,                  # 分析近3年数据
    end_date=None,           # 默认为今天
    show_fig=False,          # 不显示图表窗口
    save_fig=True            # 保存图表到文件
)
```

### 批量分析

```python
# 获取所有指数信息
index_info_df = SETTING.TUSHARE_PRO.index_basic()

# 筛选目标指数
target_indices = ["中证1000", "中证500", "沪深300"]
filtered_df = index_info_df[index_info_df.name.isin(target_indices)]

# 批量分析
for _, row in filtered_df.iterrows():
    analysis_index(
        ts_code=row["ts_code"],
        name=row["name"],
        N=SETTING.N,
        end_date=SETTING.END_DATE
    )
```

## 📊 输出说明

程序运行后会生成以下输出：

### 1. 控制台日志

```
2026-05-02 15:30:00 | INFO     | __main__:23 | 开始分析000300.SH:沪深300
2026-05-02 15:30:01 | INFO     | workflow:44 | 2023-05-02-2026-05-02: 当前 <市盈率> 占历史百分比为 35.20
2026-05-02 15:30:01 | INFO     | workflow:46 | 2023-05-02-2026-05-02: 当前 <市净率> 占历史百分比为 42.50
2026-05-02 15:30:01 | INFO     | workflow:52 | 停止定投
```

### 2. 可视化图表

在 `export/{开始日期}-{结束日期}/` 目录下生成：

- `{指数代码}-pe.svg`：市盈率趋势图
- `{指数代码}-pb.svg`：市净率趋势图

图表特点：
- 蓝色曲线：历史估值走势
- 5色背景：标注不同估值区域
- 虚线分隔：区域边界线

## 🛠️ 技术栈

- **Python 3.13**：核心编程语言
- **Tushare**：中国股票数据接口
- **Pandas & NumPy**：数据处理和计算
- **Matplotlib**：数据可视化
- **Chinese Calendar**：中国交易日历处理
- **Pydantic Settings**：配置管理
- **uv**：快速 Python 包管理器
- **Ruff**：代码检查和格式化

## 📝 代码规范

项目使用 `ruff` 进行代码检查和格式化：

```bash
# 检查代码
ruff check .

# 自动修复问题
ruff check --fix .

# 格式化代码
ruff format .
```

- 行长度限制：150 字符
- 文档字符串风格：Google style
- 导入排序：标准库 → 第三方库 → 本地模块

## ⚠️ 注意事项

1. **API 限制**：Tushare API 有调用频率限制，大量分析时请注意控制请求速度
2. **数据延迟**：指数数据可能存在 T+1 延迟，以实际交易日数据为准
3. **投资风险**：本工具仅供参考，不构成任何投资建议，投资有风险，入市需谨慎
4. **历史数据**：建议使用至少 3 年的历史数据进行分析（N >= 1095）
5. **字体支持**：图表使用 SimHei（黑体）字体显示中文，Windows 系统自带，Linux/Mac 可能需要手动安装

## 🤝 贡献指南

欢迎提交 Issue 和 Pull Request！

在提交代码前，请确保：

1. 代码通过 `ruff check` 检查
2. 代码经过 `ruff format` 格式化
3. 添加适当的文档字符串
4. 更新相关文档

## 📄 许可证

[MIT License](LICENSE)

## 📮 联系方式

如有问题或建议，欢迎通过以下方式联系：

- 提交 [Issue](../../issues)
- 发送 [Pull Request](../../pulls)

---

**免责声明**：本工具仅供学习和研究使用，不构成任何投资建议。投资有风险，决策需谨慎。
