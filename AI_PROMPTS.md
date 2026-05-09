# Agent 交互日志

**团队名称：** [填写你的团队名称]  
**成员名单：** [填写成员1, 成员2, 成员3]  
**使用的 AI Coding Agent 工具：** Codex / GPT-5

---

## 交互记录

### 1. 用户初始指令

```text
按照 README.md 和 5G路测信号可视化指挥大屏详细设计文档.md 实现，要求尽善尽美
```

### 2. Agent 执行过程摘要

1. 阅读 `README.md`，确认比赛要求：使用纯 Python 框架，读取 `data/signal_samples.csv`，实现地图、RSRP 着色、图表、侧边栏联动、3D 地图和单元测试。
2. 阅读 `5G路测信号可视化指挥大屏详细设计文档.md`，确认推荐方案为 `Streamlit + PyDeck + Plotly + CSS 深度定制`。
3. 检查初始工程，发现 `app.py` 仍是 Streamlit 占位页，`requirements.txt` 缺少 `plotly` 和 `pytest`。
4. 检查数据字段，确认样例包含 `Latitude`、`Longitude`、`CellID`、`Band`、`RSRP_dBm`、`SINR_dB`、`TerminalType`、`Download_Mbps`。
5. 将项目重构为模块化结构：
   - `src/data_loader.py`：CSV 读取、字段别名兼容、必要字段校验。
   - `src/preprocess.py`：数值清洗、范围裁剪、信号分级、颜色映射、高度映射、派生上传速率和时间。
   - `src/filters.py`：Band、终端、RSRP、SINR、Cell ID、弱覆盖和下载速率筛选。
   - `src/metrics.py`：KPI、弱覆盖占比、数据完整度等指标计算。
   - `src/map_layers.py`：PyDeck 3D 信号柱、采样点、弱覆盖热力和 Hexagon 信号山脉。
   - `src/charts.py`：频段分布、终端占比、覆盖等级分布、RSRP/SINR 趋势。
   - `src/styles.py`：未来科技风指挥大屏 CSS。
6. 重写 `app.py`，完成顶部 Header、侧边栏联动筛选、KPI 卡、三栏大屏布局、3D 地图、右侧分析面板、底部趋势和明细表。
7. 更新 `README.md`，补充功能说明、运行方式、数据字段、信号分级和测试命令。
8. 更新 `requirements.txt`，增加 `plotly` 与 `pytest`。
9. 新增 `tests/test_signal_dashboard.py`，覆盖数据加载、信号分级、预处理、筛选和 KPI。
10. 创建 `.venv`，安装依赖，执行验证。

### 3. 验证记录

```text
.venv/bin/python -m pytest -q
.....                                                                    [100%]
5 passed in 0.22s
```

```text
Streamlit AppTest:
exception_count 0
```

```text
curl -I http://127.0.0.1:8501
HTTP/1.1 200 OK
```

### 4. 当前运行方式

```bash
.venv/bin/streamlit run app.py --server.headless true --server.port 8501 --browser.gatherUsageStats false
```

本地访问地址：

```text
http://localhost:8501
```

### 5. 后续视觉细化记录

在初版实现后，继续根据页面截图反馈进行多轮细化：

1. 隐藏 Streamlit 顶部工具条和 Deploy/状态区域，减少主图上方白色边框。
2. 将底部明细表从 `st.dataframe` 改为深蓝自定义 HTML 表格，提高文字对比度。
3. 将主图改为标签页形式：`3D 信号柱`、`信号山脉`、`3D 曲面热场`。
4. 调整 PyDeck 柱体高度、半径、点云透明度和描边，降低突兀感。
5. 修正 Plotly 饼图文字颜色、图例间距、圆环尺寸和趋势图坐标轴文字位置。
6. 将主布局对齐为 `1:3:1`，使中间地图与上方中间三个 KPI 对齐。
7. 新增 `遗留事务.md`，记录真实 3D 曲面拟合的后续调研方向。
8. 新增 `screenshots/` 运行截图和 `交付清单.md`。
