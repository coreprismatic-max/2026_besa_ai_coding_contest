# 5G 路测信号可视化指挥大屏

一个基于 **Streamlit + PyDeck + Plotly** 的 5G 路测数据可视化系统。项目读取 `data/signal_samples.csv`，将经纬度、Cell ID、频段、RSRP、SINR、终端类型和下载速率等字段转化为可交互的本地 Web 指挥大屏。

## 功能亮点

- **3D 作战地图**：PyDeck `ColumnLayer` 以 3D 信号柱展示采样点，柱高随下载速率变化，颜色随 RSRP 信号强度变化。
- **弱覆盖热力**：可打开 RSRP `< -110 dBm` 的弱覆盖热区，快速定位告警区域。
- **信号山脉模式**：提供 Hexagon 聚合视图，用空间起伏呈现区域覆盖态势。
- **实时联动筛选**：侧边栏支持 Band、终端类型、RSRP、SINR、Cell ID、最低下载速率和弱覆盖筛选，地图、KPI、图表、表格同步刷新。
- **运营 KPI**：展示总采样点、平均 RSRP、平均 SINR、活跃小区数、平均下载速率、弱覆盖占比、数据完整度等指标。
- **分析图表**：包含频段分布、终端类型占比、覆盖等级分布、RSRP/SINR 走势。
- **科技大屏风格**：深色网格背景、青蓝霓虹边框、HUD 标题、玻璃拟态指标卡，适合作品展示和比赛验收。
- **工程化结构**：核心逻辑拆分到 `src/`，并提供 pytest 单元测试。

## 项目结构

```text
.
├── app.py
├── requirements.txt
├── AI_PROMPTS.md
├── data/
│   └── signal_samples.csv
├── screenshots/
│   ├── 01-dashboard-overview.png
│   ├── 02-mountain-view.png
│   └── 03-surface-view.png
├── src/
│   ├── charts.py
│   ├── data_loader.py
│   ├── filters.py
│   ├── map_layers.py
│   ├── metrics.py
│   ├── preprocess.py
│   └── styles.py
└── tests/
    └── test_signal_dashboard.py
```

## 快速运行

1. 安装依赖：

```bash
pip install -r requirements.txt
```

2. 启动应用：

```bash
streamlit run app.py
```

3. 浏览器访问 Streamlit 输出的本地地址，通常是：

```text
http://localhost:8501
```

## 数据字段

应用会自动兼容常见字段别名，并统一成以下核心字段：

| 字段 | 含义 |
| --- | --- |
| `Latitude` / `Longitude` | 路测采样点经纬度 |
| `CellID` | 小区 ID |
| `Band` | 5G 频段 |
| `RSRP_dBm` | 信号强度 |
| `SINR_dB` | 信噪比 |
| `TerminalType` / `Device_Type` | 终端类型 |
| `Download_Mbps` | 下载速率 |

如果源数据缺少 `Upload_Mbps` 或 `Timestamp`，应用会根据下载速率和行序自动生成展示字段，保证大屏完整运行。

## 信号分级

| RSRP 范围 | 等级 | 颜色含义 |
| --- | --- | --- |
| `>= -80 dBm` | 优秀 | 青绿色，覆盖极佳 |
| `[-100, -80)` | 良好 | 黄绿色，覆盖良好 |
| `[-110, -100)` | 一般 | 黄色，需要关注 |
| `[-120, -110)` | 较差 | 橙色，弱覆盖 |
| `< -120 dBm` | 极差 | 红色，告警区域 |

## 测试

```bash
pytest
```

测试覆盖数据加载、字段预处理、RSRP 分级、筛选逻辑和 KPI 计算。

## 运行截图

### 指挥大屏总览

![指挥大屏总览](screenshots/5G%20路测信号可视化指挥大屏截图1.png)

### 信号山脉视图

![RSRP / SINR 走势与弱覆盖明细](screenshots/5G%20路测信号可视化指挥大屏截图2.png)

### 3D 曲面热场视图

![3D 曲面热场视图](screenshots/5G%20路测信号可视化指挥大屏截图3.png)

## 交付说明

本仓库已包含比赛要求的核心交付物：

- 源代码：`app.py` 与 `src/`
- 依赖文件：`requirements.txt`
- 项目说明：`README.md`
- Agent 交互日志：`AI_PROMPTS.md`
- 数据文件：`data/signal_samples.csv`
- 运行截图：`screenshots/`
