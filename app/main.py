from __future__ import annotations

import sys

from PySide6.QtWidgets import QApplication

from app.exception_handler import install_global_exception_handler
from app.logging_config import setup_logging
from app.main_window import MainWindow
from app.module_registry import load_modules
from app.paths import build_paths, ensure_app_dirs


def main() -> int:
    app = QApplication(sys.argv)

    paths = build_paths()
    ensure_app_dirs(paths)

    modules = load_modules()
    window = MainWindow(modules)

    logger = setup_logging(window.append_log)
    install_global_exception_handler(logger)

    logger.info("项目目录: %s", paths.project_root)
    logger.info("数据目录: %s", paths.data_dir)
    logger.info("配置目录: %s", paths.config_dir)
    logger.info("输出目录: %s", paths.output_dir)

    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
