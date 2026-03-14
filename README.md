# InstantOutlook

[English](#english) | [中文](#中文)

<a id="english"></a>

## English

### Overview

**InstantOutlook** is a web-based severe weather outlook rendering tool inspired by the Storm Prediction Center (SPC) style. It allows forecasters to draw weather alerts on an interactive map and generate publication-ready PNG maps with proper Lambert Conformal Conic projections.

### Features

- **Three Prediction Modes:**
  - **Mode A - Outlook**: Draw polygons on a map and assign probabilistic severe weather risk levels (TSTM, MRGL, SLGT, ENH, MDT, HIGH)
  - **Mode B - Nowcast**: Select counties and apply alert colors (RED, ORANGE, YELLOW, BLUE) for real-time severe weather nowcasting
  - **Mode C - Warning**: Draw polygons and classify as tornado (TOR) or severe thunderstorm (SVR) warnings

- **Professional Map Rendering:**
  - Lambert Conformal Conic projection (the standard for U.S. weather products)
  - Base map with country borders, provincial boundaries, and county outlines
  - Publication-ready PNG export (1630×1110 px at 100 DPI)
  - Automatic text placement for forecaster name, organization, and timing information

- **Interactive Web Interface:**
  - Leaflet.js-based interactive map with drawing tools (Leaflet.Draw)
  - Real-time polygon/feature management
  - Instant PNG download

### System Requirements

- **Python**: 3.11 or later
- **Operating System**: Linux, macOS, or Windows
- **Memory**: 2+ GB recommended (for data loading)
- **Internet**: Required for initial dependency installation (if using external repositories)

### ⚡ Quick Start (Recommended)

**See [QUICK_START.md](QUICK_START.md) for simple step-by-step instructions for your OS!**

#### 🪟 Windows:
```bash
# Double-click install-windows.bat, then double-click start-instantoutlook.bat
```

#### 🍎 macOS / 🐧 Linux:
```bash
bash install-unix.sh
bash start-instantoutlook.sh
```

---

### Installation (Detailed)

#### 1. Clone the Repository
```bash
git clone https://github.com/KitaujiCheng/InstantOutlook.git
cd InstantOutlook
```

#### 2. Set Up Python Environment

**Option A: Automated setup (Recommended)**

- **Windows**: Double-click `install-windows.bat`
- **macOS/Linux**: Run `bash install-unix.sh`

**Option B: Manual setup with venv**
```bash
cd backend
python3.11 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

**Option C: Using conda (Best for Cartopy issues)**
```bash
conda env create -f environment.yml
conda activate instantoutlook
```

#### 3. Install Dependencies

If using manual venv setup:

```bash
cd backend
pip install -e .
```

If using conda, dependencies are already installed (skip this step).

**Note on Cartopy Installation:** On some systems, installing Cartopy may require system-level dependencies:
- **Ubuntu/Debian**: `sudo apt-get install libgeos-dev libproj-dev libgdal-dev`
- **macOS**: `brew install proj geos gdal`
- **Windows**: Use conda or pre-built wheels (see [TROUBLESHOOTING.md](TROUBLESHOOTING.md) if pip fails)

### Usage

#### Quick Start

From the project root directory:

**Windows:**
```bash
# Method 1: Double-click the batch file (easiest)
start-instantoutlook.bat

# Method 2: Run from command prompt
backend\.venv\Scripts\activate.bat && python run.py
```

**macOS/Linux:**
```bash
# Method 1: Run the shell script
bash start-instantoutlook.sh

# Method 2: Activate venv manually
source backend/.venv/bin/activate
python run.py
```

This will:
1. Start the FastAPI backend server on `http://localhost:8765`
2. Automatically open the web interface in your default browser

Or for detailed instructions, see [QUICK_START.md](QUICK_START.md)

#### Using the Web Interface

1. **Select a Mode**: Click one of the three tabs at the top (Outlook, Nowcast, or Warning)

2. **Configure Metadata:**
   - Forecast Day: Select 1-7
   - Organization: (optional) Your organization name
   - Forecaster: Your name or ID
   - Timing information (Issued Time, Valid Start/End)

3. **Draw or Select:**
   - **Mode A/C**: Use the drawing tools to draw polygons
   - **Mode B**: Click counties to select them
   
4. **Assign Properties:**
   - **Mode A**: Select risk level (TSTM, MRGL, SLGT, ENH, MDT, HIGH)
   - **Mode B**: Select alert color (RED, ORANGE, YELLOW, BLUE)
   - **Mode C**: Select warning type (TOR, SVR)

5. **Export**: Click "Export PNG" to download the rendered map

### File Structure

```
InstantOutlook/
├── README.md                      # This file
├── .gitignore                     # Git ignore configuration
├── run.py                         # Quick-start launcher script
├── gadm41_CHN.gpkg               # GADM v4.1 geospatial database (source data)
│
├── backend/
│   ├── pyproject.toml            # Python dependencies
│   ├── server.py                 # FastAPI application & routes
│   ├── render_common.py          # Shared rendering utilities
│   ├── render_outlook.py         # Mode A rendering logic
│   ├── render_nowcast.py         # Mode B rendering logic
│   ├── render_warning.py         # Mode C rendering logic
│   ├── borders_loader.py         # Geospatial data loading
│   └── .venv/                    # Python virtual environment (git-ignored)
│
├── frontend/
│   └── index.html                # Single-page web application
│
├── borders/
│   ├── country.geojson           # National boundary (China)
│   ├── provinces.geojson         # Provincial boundaries
│   ├── counties_simplified.geojson   # County boundaries (simplified)
│
├── output/                        # Test output directory (git-ignored)
│
└── scripts/
    └── prepare_counties.py        # Data preparation script
```

### API Endpoints

#### Health Check
```
GET /health
```
Returns: `{"ok": true}`

#### Get Boundary Data
```
GET /api/borders/{name}
```
Parameters:
- `name`: One of `country`, `provinces`, `counties_simplified`

Returns: GeoJSON FeatureCollection

#### Render Outlook
```
POST /render/outlook
Content-Type: application/json

{
  "geojson": {
    "type": "FeatureCollection",
    "features": [...]
  },
  "day": 1,
  "organization": "Your Org",
  "forecaster": "Name",
  "issued_time": "0600Z 03/09/2026",
  "valid_start": "1200Z Tue 03/10",
  "valid_end": "1200Z Wed 03/11"
}
```
Returns: PNG image (image/png)

#### Render Nowcast
```
POST /render/nowcast
Content-Type: application/json

{
  "county_alerts": [
    {"gid": "CHN.35.3.4_1", "color": "RED"},
    {"gid": "CHN.35.3.5_1", "color": "ORANGE"}
  ],
  "organization": "Your Org",
  "forecaster": "Name"
}
```
Returns: PNG image (image/png)

#### Render Warning
```
POST /render/warning
Content-Type: application/json

{
  "geojson": {
    "type": "FeatureCollection",
    "features": [...]
  },
  "organization": "Your Org",
  "forecaster": "Name"
}
```
Returns: PNG image (image/png)

### Geospatial Data

#### Data Sources
- **GADM v4.1**: Administrative boundaries (countries, provinces, districts, counties)
- **GeoJSON Files**: Simplified derivatives for faster processing

#### County ID Format
The `gid` parameter in Mode B uses the format: `CHN.XX.YY.ZZ_1`
- `CHN`: Country code (China)
- `XX`: Province GADM ID
- `YY`: City GADM ID
- `ZZ`: County GADM ID
- `_1`: Index suffix

List of available county GIDs can be retrieved from the `GET /api/borders/counties_simplified` endpoint.

### Troubleshooting

#### Issue: "Module not found: geopandas"
**Solution**: Ensure all dependencies are installed. If upgrading from an old environment, run:
```bash
cd backend
rm -rf .venv
python3.11 -m venv .venv
source .venv/bin/activate
pip install -e .
```

#### Issue: "Port 8765 already in use"
**Solution**: Change the port in `run.py` or kill the existing process:
```bash
lsof -ti:8765 | xargs kill -9
```

#### Issue: Cartopy installation fails
**Solution**: Install system dependencies first (see Installation section), then retry pip install.

#### Issue: "Cannot load county data"
**Solution**: Verify that `borders/counties_simplified.geojson` exists and is readable:
```bash
ls -lh borders/counties_simplified.geojson
```

**For more troubleshooting tips, see [TROUBLESHOOTING.md](TROUBLESHOOTING.md)**

### Cross-Platform Compatibility

InstantOutlook is fully compatible with:
- ✅ **Windows 10+** (using `install-windows.bat` and `start-instantoutlook.bat`)
- ✅ **macOS 10.14+** (using `install-unix.sh` and `start-instantoutlook.sh`)
- ✅ **Linux** (Ubuntu/Debian, using `install-unix.sh` and `start-instantoutlook.sh`)

All three operating systems use the same Python code and web interface. The only difference is the installation and startup scripts.

### Distribution & Release

This project is distributed in several ways:

1. **Source Code** → GitHub repository (recommended for developers)
2. **Automated Setup Scripts** → `install-*.bat` and `install-*.sh` for one-click setup
3. **Conda Environment** → `environment.yml` for simplified dependency management
4. **Portable Options** → See [PACKAGING.md](PACKAGING.md) for PyInstaller and Docker alternatives

See [PACKAGING.md](PACKAGING.md) for detailed information about packaging, distribution options, and release strategies.

### License

[Add your license here - e.g., MIT, GPL, etc.]

### Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/your-feature`)
3. Commit your changes (`git commit -am 'Add feature'`)
4. Push to the branch (`git push origin feature/your-feature`)
5. Submit a Pull Request

---

<a id="中文"></a>

## 中文

### 项目简介

**InstantOutlook** 是一款基于美国风暴预测中心（SPC）风格的网络版恶劣天气预报渲染工具。它允许预报员在交互式地图上绘制天气预警区域，并生成具有正确兰伯特等保圆锥投影的出版级PNG地图。

### 功能特性

- **三种预报模式:**
  - **模式 A - 前景**: 在地图上绘制多边形并分配概率性恶劣天气风险等级（TSTM、MRGL、SLGT、ENH、MDT、HIGH）
  - **模式 B - 逐小时预报**: 选择县级行政区并应用警报颜色（红、橙、黄、蓝）进行实时恶劣天气逐小时预报
  - **模式 C - 预警**: 绘制多边形并分类为龙卷风（TOR）或强雷暴（SVR）预警

- **专业地图渲染:**
  - 兰伯特等保圆锥投影（美国天气产品的标准投影）
  - 包含国界、省界和县界的基础地图
  - 出版级PNG导出（1630×1110像素，100 DPI）
  - 自动放置预报员名称、机构和时间信息文本

- **交互式网络界面:**
  - 基于Leaflet.js的交互式地图和绘图工具（Leaflet.Draw）
  - 实时管理多边形和要素
  - 即时PNG下载

### 系统要求

- **Python**: 3.11 或更高版本
- **操作系统**: Linux、macOS 或 Windows
- **内存**: 推荐 2GB+ （用于数据加载）
- **网络**: 初次安装依赖时需要网络连接

### ⚡ 快速开始（推荐）

**查看 [QUICK_START.md](QUICK_START.md) 获取针对你的操作系统的简单步骤！**

#### 🪟 Windows:
```bash
# 双击 install-windows.bat，然后双击 start-instantoutlook.bat
```

#### 🍎 macOS / 🐧 Linux:
```bash
bash install-unix.sh
bash start-instantoutlook.sh
```

---

### 安装指南（详细版）

#### 1. 克隆仓库
```bash
git clone https://github.com/KitaujiCheng/InstantOutlook.git
cd InstantOutlook
```

#### 2. 创建Python环境

**选项 A: 自动安装（推荐）**

- **Windows**: 双击 `install-windows.bat`
- **macOS/Linux**: 运行 `bash install-unix.sh`

**选项 B: 使用 venv 手动安装**
```bash
cd backend
python3.11 -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
```

**选项 C: 使用 conda（最佳解决 Cartopy 问题）**
```bash
conda env create -f environment.yml
conda activate instantoutlook
```

#### 3. 安装依赖

如使用手动 venv 设置：

```bash
cd backend
pip install -e .
```

如使用 conda，依赖已自动安装（跳过此步）。

**Cartopy 安装注意事项**: 在某些系统上，安装 Cartopy 可能需要系统级依赖：
- **Ubuntu/Debian**: `sudo apt-get install libgeos-dev libproj-dev libgdal-dev`
- **macOS**: `brew install proj geos gdal`
- **Windows**: 使用 conda 或预编译轮子（如 pip 失败，见 [TROUBLESHOOTING.md](TROUBLESHOOTING.md))

### 使用方法

#### 快速启动

在项目根目录运行：

**Windows:**
```bash
# 方式 1: 双击批处理文件（最简单）
start-instantoutlook.bat

# 方式 2: 从命令提示符运行
backend\.venv\Scripts\activate.bat && python run.py
```

**macOS/Linux:**
```bash
# 方式 1: 运行脚本
bash start-instantoutlook.sh

# 方式 2: 手动激活虚拟环境
source backend/.venv/bin/activate
python run.py
```

这会：
1. 启动 FastAPI 后端服务器（地址：`http://localhost:8765`）
2. 自动在默认浏览器中打开网页界面

或查看 [QUICK_START.md](QUICK_START.md) 获取详细说明

#### 网页界面使用步骤

1. **选择模式**: 点击顶部的三个选项卡之一（前景、逐小时预报或预警）

2. **配置元数据:**
   - 预报天数：选择 1-7
   - 机构名称：(可选) 你的机构名称
   - 预报员：你的名字或ID
   - 时间信息（发布时间、有效时间段）

3. **绘制或选择:**
   - **模式 A/C**: 使用绘图工具在地图上绘制多边形
   - **模式 B**: 点击县级行政区选择
   
4. **分配属性:**
   - **模式 A**: 选择风险等级（TSTM、MRGL、SLGT、ENH、MDT、HIGH）
   - **模式 B**: 选择警报颜色（红、橙、黄、蓝）
   - **模式 C**: 选择预警类型（龙卷风、强雷暴）

5. **导出**: 点击"导出PNG"按钮下载渲染后的地图

### 文件结构

```
InstantOutlook/
├── README.md                      # 本文件
├── .gitignore                     # Git忽略配置
├── run.py                         # 快速启动脚本
├── gadm41_CHN.gpkg               # GADM v4.1 地理空间数据库（源数据）
│
├── backend/
│   ├── pyproject.toml            # Python依赖配置
│   ├── server.py                 # FastAPI应用及路由
│   ├── render_common.py          # 共用渲染工具函数
│   ├── render_outlook.py         # 模式A渲染逻辑
│   ├── render_nowcast.py         # 模式B渲染逻辑
│   ├── render_warning.py         # 模式C渲染逻辑
│   ├── borders_loader.py         # 地理空间数据加载
│   └── .venv/                    # Python虚拟环境（git忽略）
│
├── frontend/
│   └── index.html                # 单页网页应用
│
├── borders/
│   ├── country.geojson           # 国界数据
│   ├── provinces.geojson         # 省界数据
│   ├── counties_simplified.geojson   # 县级边界（简化版）
│
├── output/                        # 测试输出目录（git忽略）
│
└── scripts/
    └── prepare_counties.py        # 数据准备脚本
```

### API 端点

#### 健康检查
```
GET /health
```
返回: `{"ok": true}`

#### 获取边界数据
```
GET /api/borders/{name}
```
参数:
- `name`: `country`、`provinces` 或 `counties_simplified`

返回: GeoJSON FeatureCollection

#### 渲染前景
```
POST /render/outlook
Content-Type: application/json

{
  "geojson": {
    "type": "FeatureCollection",
    "features": [...]
  },
  "day": 1,
  "organization": "机构名称",
  "forecaster": "预报员名称",
  "issued_time": "0600Z 03/09/2026",
  "valid_start": "1200Z Tue 03/10",
  "valid_end": "1200Z Wed 03/11"
}
```
返回: PNG图像 (image/png)

#### 渲染逐小时预报
```
POST /render/nowcast
Content-Type: application/json

{
  "county_alerts": [
    {"gid": "CHN.35.3.4_1", "color": "RED"},
    {"gid": "CHN.35.3.5_1", "color": "ORANGE"}
  ],
  "organization": "机构名称",
  "forecaster": "预报员名称"
}
```
返回: PNG图像 (image/png)

#### 渲染预警
```
POST /render/warning
Content-Type: application/json

{
  "geojson": {
    "type": "FeatureCollection",
    "features": [...]
  },
  "organization": "机构名称",
  "forecaster": "预报员名称"
}
```
返回: PNG图像 (image/png)

### 地理空间数据

#### 数据来源
- **GADM v4.1**: 行政边界（国家、省、市、县）
- **GeoJSON文件**: 为提高处理速度而简化的副产品

#### 县级ID格式
模式B中的 `gid` 参数格式为：`CHN.XX.YY.ZZ_1`
- `CHN`: 国家代码（中国）
- `XX`: 省级GADM ID
- `YY`: 市级GADM ID
- `ZZ`: 县级GADM ID
- `_1`: 索引后缀

可用的县级GID列表可通过 `GET /api/borders/counties_simplified` 端点获取。

### 故障排除

#### 问题: "模块未找到: geopandas"
**解决方案**: 确保所有依赖已安装。如需升级环境，运行：
```bash
cd backend
rm -rf .venv
python3.11 -m venv .venv
source .venv/bin/activate
pip install -e .
```

#### 问题: "端口 8765 已被占用"
**解决方案**: 修改 `run.py` 中的端口，或杀死现有进程：
```bash
lsof -ti:8765 | xargs kill -9
```

#### 问题: Cartopy 安装失败
**解决方案**: 先安装系统依赖（见安装指南），然后重试 pip install。

#### 问题: "无法加载县级数据"
**解决方案**: 验证 `borders/counties_simplified.geojson` 文件是否存在且可读：
```bash
ls -lh borders/counties_simplified.geojson
```

**更多故障排除提示，见 [TROUBLESHOOTING.md](TROUBLESHOOTING.md)**

### 跨平台兼容性

InstantOutlook 完全兼容以下系统：
- ✅ **Windows 10+** (使用 `install-windows.bat` 和 `start-instantoutlook.bat`)
- ✅ **macOS 10.14+** (使用 `install-unix.sh` 和 `start-instantoutlook.sh`)
- ✅ **Linux** (Ubuntu/Debian，使用 `install-unix.sh` 和 `start-instantoutlook.sh`)

三个操作系统都使用相同的 Python 代码和网页界面。区别仅在安装和启动脚本。

### 分发和发布

本项目通过多种方式分发：

1. **源代码** → GitHub 仓库（推荐给开发者）
2. **自动化脚本** → `install-*.bat` 和 `install-*.sh` 用于一键安装
3. **Conda 环境** → `environment.yml` 用于简化依赖管理
4. **便携选项** → 见 [PACKAGING.md](PACKAGING.md) 获取 PyInstaller 和 Docker 替代方案

详见 [PACKAGING.md](PACKAGING.md) 了解打包、分发选项和发布策略。

### 许可证

MIT

### 贡献指南

欢迎贡献！请按以下步骤操作：
1. Fork 本仓库
2. 创建特性分支（`git checkout -b feature/your-feature`）
3. 提交更改（`git commit -am 'Add feature'`）
4. 推送到分支（`git push origin feature/your-feature`）
5. 提交 Pull Request

---

**Last Updated**: March 2026 ( π Day! )
