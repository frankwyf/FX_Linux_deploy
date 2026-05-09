# CurrencyLens（中文）

## 项目简介

CurrencyLens 是一个基于 Streamlit 的外汇分析 Web 仪表盘。
支持从 Yahoo Finance 获取数据，并提供多种分析模块：

- K线图
- 日收益率分析
- 滚动统计
- 布林带
- 线性回归价格预测
- 蒙特卡洛模拟
- Prophet 时序预测
- ADF 平稳性检验
- 相关性矩阵

## 安装步骤

1. 创建虚拟环境
2. 激活虚拟环境
3. 安装运行依赖

Windows PowerShell：
- python -m venv .venv
- .\.venv\Scripts\Activate.ps1
- pip install -r requirements.txt

Linux/macOS：
- python3 -m venv .venv
- source .venv/bin/activate
- pip install -r requirements.txt

## 启动 Web 应用

- streamlit run app/web_app.py

默认访问地址为 http://localhost:8501。

## 可选：打包为可执行文件

打包是可选能力，主要用于部署便利。

1. 安装构建依赖：
- pip install -r requirements-build.txt

2. 执行打包：
- pyinstaller FX_Forecast.spec --clean

## Linux 服务器部署建议

建议优先采用 Web 服务部署方式：

- 安装系统 Python 与运行依赖
- 使用 systemd 管理 Streamlit 进程
- 使用 Nginx 做反向代理（可选）

## 安全与开源说明

- 不要提交本地虚拟环境
- 不要提交打包产物
- 不要提交机器绝对路径
- 密钥请放在环境变量或本地未跟踪配置文件中
