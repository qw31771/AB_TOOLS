# -*- coding: utf-8 -*-
"""Abqt 逻辑实现 — Qt 通用行为辅助（非可视控件）

本文件只放「行为/逻辑」，不放任何新增的可视控件；
所有函数均应保持无状态、可重复调用。
"""
import contextlib

from PySide2 import QtCore, QtWidgets
from shiboken2 import isValid


def is_alive(widget) -> bool:
    """判断 Qt 控件（含已被销毁的 Python 包装）是否仍可安全访问

    Args:
        widget: QWidget|None - 待判断的控件

    Returns:
        bool: 仍存活返回 True，None/已销毁返回 False
    """
    if widget is None:
        return False
    try:
        return isValid(widget)
    except Exception:
        return False


def center_on_parent(widget, reference=None) -> None:
    """把窗口移动到参考控件（默认父窗口/当前激活窗口）的中心

    Qt 没有内置的“居中到父窗口”，对话框弹出时常需要手动计算位置。

    Args:
        widget: QWidget - 需要居中的窗口/对话框
        reference: QWidget|None - 参考控件；None 时取 parentWidget()，
            再退回 QApplication.activeWindow()
    """
    if not is_alive(widget):
        return

    target = reference or widget.parentWidget()
    if not is_alive(target):
        target = QtWidgets.QApplication.activeWindow()
    if not is_alive(target):
        return

    geo = target.frameGeometry()
    widget.move(geo.center() - widget.rect().center())


@contextlib.contextmanager
def wait_cursor():
    """等待光标上下文（Qt 没有现成的 with 写法）

    Usage:
        with wait_cursor():
            do_slow_work()

    Yields:
        None
    """
    app = QtWidgets.QApplication.instance()
    if app is None:
        yield
        return

    app.setOverrideCursor(QtCore.Qt.WaitCursor)
    try:
        yield
    finally:
        app.restoreOverrideCursor()


def repolish(widget) -> None:
    """动态属性/状态变化后强制重新计算 QSS

    Qt 不会因 setProperty 自动刷新样式，需要 unpolish + polish。

    Args:
        widget: QWidget - 需要刷新样式的控件
    """
    if not is_alive(widget):
        return
    style = widget.style()
    style.unpolish(widget)
    style.polish(widget)
    widget.update()
