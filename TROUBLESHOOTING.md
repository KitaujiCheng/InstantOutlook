# 安装问题排查指南 / Troubleshooting Guide

## [中文](#中文) | [English](#english)

---

<a id="english"></a>

## English

### General Issues

#### 1. "Python not found" / "python: command not found"

**Symptoms:** Error appears when running setup scripts or python commands

**Solutions:**

- **Windows:**
  - Download Python from https://www.python.org/downloads/
  - **IMPORTANT**: Check the box "Add Python to PATH" during installation
  - Restart your computer after installation
  - Open Command Prompt and verify: `python --version`

- **macOS:**
  - Install via Homebrew: `brew install python@3.11`
  - Verify: `python3.11 --version`

- **Linux:**
  - Ubuntu/Debian: `sudo apt-get install python3.11`
  - Verify: `python3.11 --version`

---

#### 2. "Module not found: cartopy" or "No module named 'cartopy'"

**Symptoms:** Error after installation, before application starts

**Reasons:** Cartopy installation failed due to missing system dependencies

**Solutions - Try in order:**

1. **Method 1: Use Conda (Easiest on all platforms)**
   ```bash
   # Install Miniconda from: https://docs.conda.io/en/latest/miniconda.html
   # Then run:
   conda env create -f environment.yml
   conda activate instantoutlook
   python run.py
   ```

2. **Method 2: Install system dependencies first (Windows)**
   - Option A: Use Visual C++ Build Tools
     - Download: https://visualstudio.microsoft.com/downloads/
     - Select "C++ build tools" during installation
     - Retry: `pip install cartopy`
   
   - Option B: Use pre-built wheels
     ```bash
     pip install cartopy --only-binary :all:
     ```

3. **Method 3: Install system dependencies first (macOS)**
   ```bash
   brew install proj geos gdal
   cd backend
   pip install cartopy
   ```

4. **Method 4: Install system dependencies first (Linux)**
   ```bash
   # Ubuntu/Debian
   sudo apt-get install libgeos-dev libproj-dev libgdal-dev libgdal1-dev libcfitsio-dev libhdf4-dev libhdf5-dev
   
   # Then retry
   cd backend
   pip install cartopy
   ```

---

#### 3. Port 8765 is already in use

**Symptoms:** Error: "Address already in use" or "Port 8765 is in use"

**Reasons:** Another application is using the port, or a previous instance didn't shut down properly

**Solutions:**

- **Windows:**
  ```bash
  netstat -ano | findstr :8765
  taskkill /PID <PID> /F
  ```

- **macOS/Linux:**
  ```bash
  lsof -i :8765
  kill -9 <PID>
  ```

- **Alternative:** Change the port in `run.py`
  ```python
  PORT = 9000  # Change from 8765 to any available port
  ```

---

#### 4. Virtual environment activation fails

**Symptoms:** Command not found when trying to activate `.venv`

**Solutions:**

- **Windows:** You should see `(.venv)` prefix in Command Prompt
  ```bash
  # Use this, not activate.ps1 if in Command Prompt
  backend\.venv\Scripts\activate.bat
  ```

- **macOS/Linux:** Make sure script is executable
  ```bash
  chmod +x backend/.venv/bin/activate
  source backend/.venv/bin/activate
  ```

---

#### 5. Error when drawing on map / "GeoJSON parsing failed"

**Symptoms:** Cannot draw polygons or error appears after drawing

**Solutions:**

1. Clear browser cache and cookies
2. Try a different browser (Chrome/Firefox/Edge)
3. Check browser console for error messages (F12)
4. If persistent, report with the error message at GitHub Issues

---

#### 6. Application starts but map is blank or frozen

**Symptoms:** Interface loads but no map displays, or map takes very long to load

**Reasons:** Geodata files not loading, system performance issue

**Solutions:**

1. **Check if geodata files exist:**
   ```bash
   ls -lh borders/
   # Should show: country.geojson, provinces.geojson, counties_simplified.geojson
   ```

2. **Clear application cache:**
   ```bash
   # Delete backend cache
   rm -rf backend/__pycache__
   rm -rf backend/.pytest_cache
   ```

3. **Check system resources:**
   - Open Task Manager (Windows) or Activity Monitor (macOS)
   - Ensure you have >1GB free RAM
   - Close other heavy applications

4. **Restart the application**

---

#### 7. On Windows: ".bat files won't open"

**Symptoms:** Double-clicking .bat file does nothing or opens in text editor

**Solutions:**

1. **Method 1:** Reassociate file type
   - Right-click .bat file → Open with → Choose another app
   - Enable "Always use this app"
   - Select "Command Prompt"

2. **Method 2:** Run from Command Prompt directly
   ```bash
   cd C:\path\to\InstantOutlook
   install-windows.bat
   ```

3. **Method 3:** Run PowerShell as Administrator
   ```powershell
   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
   .\start-instantoutlook.bat
   ```

---

#### 8. Cartopy installation timeout

**Symptoms:** Installation hangs or takes >30 minutes

**Solutions:**

1. **Increase pip timeout:**
   ```bash
   pip install --default-timeout=1000 cartopy
   ```

2. **Use conda instead (recommended):**
   ```bash
   conda install cartopy
   ```

3. **Use specific version:**
   ```bash
   pip install cartopy==0.25.0
   ```

---

### Still Having Problems?

1. **Check your error message carefully** - Google first search term
2. **Search existing GitHub Issues**: https://github.com/yourusername/InstantOutlook/issues
3. **Create a new issue** with:
   - Your operating system and version
   - Python version (`python --version`)
   - Full error message and traceback
   - What you were trying to do

---

<a id="中文"></a>

## 中文

### 常见问题

#### 1. "Python 未找到" / "python: command not found"

**症状:** 运行安装脚本或 Python 命令时出现找不到命令的错误

**解决方案:**

- **Windows:**
  - 从 https://www.python.org/downloads/ 下载 Python
  - **重要**: 在安装时勾选"Add Python to PATH"选项
  - 安装后重启电脑
  - 打开命令提示符验证: `python --version`

- **macOS:**
  - 使用 Homebrew 安装: `brew install python@3.11`
  - 验证: `python3.11 --version`

- **Linux:**
  - Ubuntu/Debian: `sudo apt-get install python3.11`
  - 验证: `python3.11 --version`

---

#### 2. "Module not found: cartopy" 或 "No module named 'cartopy'"

**症状:** 安装完成后，应用启动时出现此错误

**原因:** Cartopy 安装失败，通常是因为缺少系统依赖库

**解决方案 - 按顺序尝试:**

1. **方法 1: 使用 Conda（所有平台上最简单）**
   ```bash
   # 从以下网址安装 Miniconda: https://docs.conda.io/en/latest/miniconda.html
   # 然后运行:
   conda env create -f environment.yml
   conda activate instantoutlook
   python run.py
   ```

2. **方法 2: 先安装系统依赖 (Windows)**
   - 选项 A: 使用 Visual C++ Build Tools
     - 下载: https://visualstudio.microsoft.com/downloads/
     - 安装时选择"C++ build tools"
     - 重试: `pip install cartopy`
   
   - 选项 B: 使用预编译轮子
     ```bash
     pip install cartopy --only-binary :all:
     ```

3. **方法 3: 先安装系统依赖 (macOS)**
   ```bash
   brew install proj geos gdal
   cd backend
   pip install cartopy
   ```

4. **方法 4: 先安装系统依赖 (Linux)**
   ```bash
   # Ubuntu/Debian
   sudo apt-get install libgeos-dev libproj-dev libgdal-dev libgdal1-dev libcfitsio-dev libhdf4-dev libhdf5-dev
   
   # 然后重试
   cd backend
   pip install cartopy
   ```

---

#### 3. 端口 8765 已被占用

**症状:** 错误信息："Address already in use" 或 "端口 8765 已在使用"

**原因:** 另一个应用正在使用该端口，或者之前的实例没有正确关闭

**解决方案:**

- **Windows:**
  ```bash
  netstat -ano | findstr :8765
  taskkill /PID <PID> /F
  ```

- **macOS/Linux:**
  ```bash
  lsof -i :8765
  kill -9 <PID>
  ```

- **替代方案:** 修改 `run.py` 中的端口
  ```python
  PORT = 9000  # 改为其他可用端口
  ```

---

#### 4. 虚拟环境激活失败

**症状:** 尝试激活 `.venv` 时命令未找到

**解决方案:**

- **Windows:** 应该会看到命令提示符前缀变为 `(.venv)`
  ```bash
  # 如果在命令提示符下，使用此方法，不要用 activate.ps1
  backend\.venv\Scripts\activate.bat
  ```

- **macOS/Linux:** 确保脚本可执行
  ```bash
  chmod +x backend/.venv/bin/activate
  source backend/.venv/bin/activate
  ```

---

#### 5. 在地图上绘制时出错 / "GeoJSON 解析失败"

**症状:** 无法在地图上绘制多边形，或绘制后显示错误

**解决方案:**

1. 清除浏览器缓存和 Cookie
2. 尝试不同的浏览器（Chrome/Firefox/Edge）
3. 按 F12 打开浏览器控制台查看错误信息
4. 如果问题持续，请在 GitHub Issues 中报告并附带错误信息

---

#### 6. 应用启动但地图为空或卡住

**症状:** 界面加载但地图不显示，或加载非常缓慢

**原因:** 地理数据文件未加载，或系统性能问题

**解决方案:**

1. **检查地理数据文件是否存在:**
   ```bash
   ls -lh borders/
   # 应该显示: country.geojson, provinces.geojson, counties_simplified.geojson
   ```

2. **清除应用缓存:**
   ```bash
   rm -rf backend/__pycache__
   rm -rf backend/.pytest_cache
   ```

3. **检查系统资源:**
   - 打开任务管理器（Windows）或活动监视器（macOS）
   - 确保有 >1GB 可用 RAM
   - 关闭其他占用资源的应用

4. **重启应用**

---

#### 7. 在 Windows 上: ".bat 文件无法打开"

**症状:** 双击 .bat 文件无反应或用文本编辑器打开

**解决方案:**

1. **方法 1:** 重新关联文件类型
   - 右键点击 .bat 文件 → 打开方式 → 选择其他应用
   - 勾选"始终使用此应用"
   - 选择"命令提示符"

2. **方法 2:** 从命令提示符直接运行
   ```bash
   cd C:\path\to\InstantOutlook
   install-windows.bat
   ```

3. **方法 3:** 用管理员身份运行 PowerShell
   ```powershell
   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
   .\start-instantoutlook.bat
   ```

---

#### 8. Cartopy 安装超时

**症状:** 安装过程卡住或需要超过 30 分钟

**解决方案:**

1. **增加 pip 超时时间:**
   ```bash
   pip install --default-timeout=1000 cartopy
   ```

2. **使用 conda 安装（推荐）:**
   ```bash
   conda install cartopy
   ```

3. **指定特定版本:**
   ```bash
   pip install cartopy==0.25.0
   ```

---

### 仍有问题?

1. **仔细阅读错误信息** - 先用谷歌搜索错误信息
2. **搜索已存在的 GitHub Issues**: https://github.com/yourusername/InstantOutlook/issues
3. **创建新 Issue** 并附带:
   - 你的操作系统和版本
   - Python 版本（`python --version`）
   - 完整的错误信息和堆栈跟踪
   - 你当时在做什么

---

**最后更新**: 2026 年 3 月
