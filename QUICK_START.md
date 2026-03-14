# InstantOutlook - 快速开始指南 / Quick Start Guide

## 🎯 三个简单步骤开始使用

### 📦 步骤 1: 下载项目 

```bash
git clone https://github.com/yourusername/InstantOutlook.git
cd InstantOutlook
```

或者[下载 ZIP](https://github.com/yourusername/InstantOutlook/archive/refs/heads/main.zip)并解压

---

## 🪟 Windows 用户

### 方式 1: 一键安装（推荐）

1. **在项目文件夹中双击** `install-windows.bat`
2. 等待安装完成（第一次会下载并安装所有依赖，可能需要 5-10 分钟）
3. 看到"Setup Complete!"消息后关闭窗口

### 方式 2: 一键启动

1. 解压项目（如果是 ZIP 格式）
2. **双击** `start-instantoutlook.bat`
3. 稍等片刻，浏览器会自动打开应用

### 方式 3: 手动运行

```bash
# 打开命令提示符，进入项目目录
cd InstantOutlook

# 激活虚拟环境
backend\.venv\Scripts\activate.bat

# 启动应用
python run.py
```

然后在浏览器中打开 http://localhost:8765

---

## 🍎 macOS 用户

### 方式 1: 一键安装（推荐）

```bash
# 打开终端，进入项目目录
cd InstantOutlook

# 运行安装脚本
bash install-unix.sh
```

等待安装完成（第一次会下载并安装所有依赖，可能需要 5-10 分钟）

### 方式 2: 一键启动

```bash
bash start-instantoutlook.sh
```

在浏览器中打开 http://localhost:8765

### 方式 3: 使用 Conda （如果已安装 anaconda/miniconda）

```bash
conda env create -f environment.yml
conda activate instantoutlook
python run.py
```

---

## 🐧 Linux 用户（Ubuntu/Debian）

### 方式 1: 一键安装（推荐）

```bash
# 打开终端，进入项目目录
cd InstantOutlook

# 运行安装脚本
bash install-unix.sh
```

脚本会自动安装系统依赖（需要输入密码）并配置环境

### 方式 2: 一键启动

```bash
bash start-instantoutlook.sh
```

在浏览器中打开 http://localhost:8765

### 方式 3: 使用 Conda

```bash
conda env create -f environment.yml
conda activate instantoutlook
python run.py
```

---

## 🔧 使用 Conda 方式（所有平台）

如果上述方式遇到 Cartopy 安装问题，使用 Conda：

1. **安装 Miniconda**（如果未安装）
   - 下载: https://docs.conda.io/en/latest/miniconda.html

2. **创建环境并启动**
   ```bash
   # Windows, macOS, Linux 都相同
   conda env create -f environment.yml
   conda activate instantoutlook
   python run.py
   ```

---

## 💡 常用命令

### 启动应用
```bash
# Windows
backend\.venv\Scripts\activate.bat && python run.py

# macOS/Linux
source backend/.venv/bin/activate && python run.py
```

### 关闭应用
```bash
# 在终端窗口按: Ctrl + C
```

### 删除虚拟环境并重新创建
```bash
# Windows
rmdir /s backend\.venv

# macOS/Linux
rm -rf backend/.venv
```

---

## ✅ 测试是否安装成功

1. 安装和启动脚本运行完毕后
2. 浏览器应该自动打开 http://localhost:8765
3. 你应该看到一个地图界面
4. 尝试在地图上绘制一个多边形

如果一切正常，恭喜！✨ 你已经成功安装了 InstantOutlook！

---

## ❓ 遇到问题?

- **查看**: [TROUBLESHOOTING.md](TROUBLESHOOTING.md) - 常见问题解答
- **查看**: [README.md](README.md) - 完整文档

---

## 📚 下一步

安装完成后，查看 README.md 学习如何使用应用的三个不同模式：
- **Mode A - Outlook**: 绘制概率性天气预报
- **Mode B - Nowcast**: 选择县级地区发布逐小时预报
- **Mode C - Warning**: 绘制龙卷风和强雷暴预警

祝你使用愉快！🚀
