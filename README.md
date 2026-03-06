# Multi-Tool Desktop Platform (PySide6)

一个基于 **PySide6** 的 Windows 桌面工具平台骨架，用于承载后续多个独立功能模块（如 BOM 对比、TTS 等）。

## 目标
- 提供统一主窗口（左侧导航 + 右侧模块页面 + 日志区）
- 提供清晰的模块注册机制（静态注册表）
- 模块间保持低耦合，便于持续扩展
- 结构适合初学者维护，并支持后续 PyInstaller 打包

## 快速开始
```bash
python -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
python -m app.main
```

## 目录结构
```text
my-first-project/
├─ app/
│  ├─ __init__.py
│  ├─ main.py                # 程序入口
│  ├─ main_window.py         # 主窗口（导航 + 页面 + 日志区）
│  ├─ module_registry.py     # 模块注册表（静态）
│  ├─ logging_config.py      # 全局日志配置（含 Qt 文本输出 handler）
│  ├─ exception_handler.py   # 全局异常处理
│  └─ paths.py               # 全局路径与基础目录创建
├─ modules/
│  ├─ __init__.py
│  ├─ base.py                # 模块元信息与接口约定
│  ├─ demo/
│  │  ├─ __init__.py
│  │  ├─ core.py             # Demo 业务逻辑
│  │  ├─ ui.py               # Demo 页面 UI
│  │  └─ module.py           # Demo 模块入口
│  └─ hello/
│     ├─ __init__.py
│     ├─ core.py
│     ├─ ui.py
│     └─ module.py
├─ data/                     # 自动创建
├─ config/                   # 自动创建
├─ output/                   # 自动创建
├─ requirements.txt
└─ README.md
```

## 如何添加新模块
1. 在 `modules/` 下创建新目录（例如 `modules/bom_compare/`）。
2. 按以下最小结构实现：
   - `core.py`：业务逻辑
   - `ui.py`：模块页面
   - `module.py`：返回模块描述信息 + `create_page` 工厂
3. 在 `app/module_registry.py` 中导入并加入注册列表。
4. 重启应用后会自动出现在左侧导航。

## PyInstaller 打包建议（后续）
- 入口建议使用 `python -m app.main` 对应的 `app/main.py`。
- 打包时可先使用：
  ```bash
  pyinstaller --name Toolbox --windowed app/main.py
  ```
- 若后续加入图标、资源文件，可在 `.spec` 中统一管理。
