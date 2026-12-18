# -*- coding: utf-8 -*-
"""Abqt — UI 逻辑/行为层

职责：集中存放 Qt 原生没有现成实现、又会被多个界面复用的「行为逻辑」，
      与 AbWidgets（可视控件）分离，避免工具函数散落到各个脚本。

使用方式:
    from ab_tools.ui import Abqt

    Abqt.is_alive(widget)           # 控件是否仍存活
    Abqt.center_on_parent(dialog)   # 窗口居中到父窗口/参考控件
    with Abqt.wait_cursor():        # 等待光标
        ...
    Abqt.repolish(widget)           # 动态属性变化后刷新 QSS

扩展方式:
    在 helpers.py（或新增同级模块）实现逻辑 → 在此导入并加入 __all__。
    可视控件仍然放 AbWidgets/，不要混入本包。
"""

from .helpers import center_on_parent, is_alive, repolish, wait_cursor

__all__ = [
    "center_on_parent",
    "is_alive",
    "repolish",
    "wait_cursor",
]
