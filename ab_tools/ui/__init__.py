# -*- coding: utf-8 -*-
"""UI 表现层接口

职责：创建/显示主窗口，广播 UI 生命周期事件；对外暴露三个子包：
    - AbWidgets：可复用基础控件（view）
    - AbGui：完整交互 UI 组件
    - Abqt：Qt 行为/逻辑工具（非可视）

使用方式:
    from ab_tools import ui
    ui.show()                        # 显示停靠面板

    from ab_tools.ui import Abqt, AbGui, AbWidgets
    Abqt.is_alive(widget)            # 复用 UI 逻辑工具
"""
from . import Abqt
from . import AbGui
from . import main_window
from . import AbWidgets


def show():
    """显示停靠在 Maya 右侧的主窗口

    Returns:
        ABToolsWindow|None: 窗口实例；batch/界面未就绪时返回 None
    """
    window = main_window.show_main_ui()
    if window is not None:
        from .. import config, eventManager
        eventManager.emit(eventManager.UI_OPENED, config.Name.Window_Id)
    return window


__all__ = ["Abqt", "AbGui", "AbWidgets", "main_window", "show"]
