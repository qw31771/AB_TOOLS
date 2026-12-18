# -*- coding: utf-8 -*-
"""主窗口 — 负责窗口配置、内容区管理与布局编排"""
from PySide2 import QtWidgets, QtCore, QtGui
from shiboken2 import wrapInstance
import maya.OpenMayaUI as omui
from .. import config
from .AbWidgets.statusbar import StatusBar
from . import AbWidgets


def _maya_main_window():
    """获取 Maya 主窗口（batch/界面未就绪时返回 None）"""
    pointer = omui.MQtUtil.mainWindow()
    if pointer is None:
        return None
    try:
        value = int(pointer)
    except (TypeError, ValueError):
        return None
    if value == 0:
        return None
    return wrapInstance(value, QtWidgets.QMainWindow)


def _clear_layout(widget_or_layout):
    """把控件的四周边距/间距清零（数值来自 config.Layout）"""
    value = int(config.Layout.MARGIN)
    widget_or_layout.setContentsMargins(value, value, value, value)


class ABToolsWindow(QtWidgets.QDockWidget):

    def __init__(self, parent=None):
        super(ABToolsWindow, self).__init__(parent)
        self.setWindowTitle(config.Name.TITLE)
        self.setObjectName(config.Name.OBJECT_NAME)
        self.setMinimumWidth(config.MainWindow.MIN_WIDTH)
        _clear_layout(self)
        self.setStyleSheet(config.MainWindow.DOCK_STYLE)

        # 中央容器 [内容区 | 侧边栏]
        central = QtWidgets.QWidget()
        central.setAttribute(QtCore.Qt.WA_StyledBackground, True)
        _clear_layout(central)
        central.setStyleSheet(config.MainWindow.CENTRAL_STYLE.format(
            bg=config.MainWindow.BG_COLOR))
        self.setWidget(central)

        layout = QtWidgets.QHBoxLayout(central)
        _clear_layout(layout)
        layout.setSpacing(int(config.Layout.SPACING))

        # 内容区
        self._content = QtWidgets.QWidget()
        self._content.setStyleSheet(config.MainWindow.CONTENT_STYLE.format(
            bg=config.MainWindow.BG_COLOR))
        content_layout = QtWidgets.QVBoxLayout(self._content)
        _clear_layout(content_layout)
        content_layout.setSpacing(int(config.Layout.SPACING))

        # 顶部图标横幅
        banner = QtWidgets.QLabel()
        banner.setFixedHeight(int(config.MainWindow.BANNER_HEIGHT))
        banner.setMinimumWidth(config.MainWindow.MIN_WIDTH)
        banner.setSizePolicy(
            QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Fixed)
        banner.setMargin(int(config.MainWindow.BANNER_PADDING))
        banner.setScaledContents(True)
        banner.setAlignment(QtCore.Qt.AlignCenter)
        icon_path = config.get_icon(config.Name.BANNER)
        pixmap = QtGui.QPixmap(icon_path)
        if not pixmap.isNull():
            banner.setPixmap(pixmap)
        content_layout.addWidget(banner)

        # 按钮栏（横幅下方）
        self._toolbar = AbWidgets.ToolBar()
        content_layout.addWidget(self._toolbar)

        # 上下可拉伸分割区
        self._splitter_init()
        content_layout.addWidget(self._splitter, 1)

        # 底部状态栏
        content_layout.addWidget(StatusBar().widget)

        layout.addWidget(self._content, 1)

        # 右侧侧边栏
        self._sidebar = AbWidgets.Sidebar(dock=self, content=self._content)
        layout.addWidget(self._sidebar)

    def _splitter_init(self):
        """上下分割区"""
        self._splitter = QtWidgets.QSplitter(QtCore.Qt.Vertical)
        self._splitter.setHandleWidth(
            int(config.MainWindow.SPLITTER_HANDLE_WIDTH))
        self._splitter.setStyleSheet(config.MainWindow.SPLITTER_STYLE.format(
            color=config.MainWindow.SPLITTER_HANDLE))

        top = QtWidgets.QWidget()
        top.setMinimumSize(int(config.Layout.MIN_SIZE),
                           int(config.Layout.MIN_SIZE))
        top.setStyleSheet(config.MainWindow.TOP_STYLE.format(
            color=config.MainWindow.TOP_BG_COLOR))
        self._splitter.addWidget(top)

        bottom = QtWidgets.QWidget()
        bottom.setMinimumSize(int(config.Layout.MIN_SIZE),
                              int(config.Layout.MIN_SIZE))
        bottom.setStyleSheet(config.MainWindow.BOTTOM_STYLE.format(
            color=config.MainWindow.BOTTOM_BG_COLOR))
        self._splitter.addWidget(bottom)

        self._splitter.setChildrenCollapsible(True)

        # 防抖保存：拖拽停止后写入 JSON，避免高频磁盘 IO 导致 4K 屏幕卡顿
        self._save_timer = QtCore.QTimer()
        self._save_timer.setSingleShot(True)
        self._save_timer.setInterval(config.MainWindow.SAVE_DEBOUNCE_MS)
        self._save_timer.timeout.connect(
            lambda: config.save_splitter_sizes(self._splitter.sizes()))
        self._splitter.splitterMoved.connect(self._save_timer.start)

        self._splitter.setSizes(config.load_splitter_sizes())

    def closeEvent(self, event):
        """关闭时释放状态栏引用，避免单例持有已销毁控件"""
        StatusBar().release()
        super(ABToolsWindow, self).closeEvent(event)


def show_main_ui():
    """创建并停靠到 Maya 右侧

    Returns:
        ABToolsWindow|None: 窗口实例；batch/界面未就绪时返回 None
    """
    maya_win = _maya_main_window()
    if maya_win is None:
        return None

    old = maya_win.findChild(QtWidgets.QDockWidget, config.Name.OBJECT_NAME)
    if old is not None:
        maya_win.removeDockWidget(old)
        old.deleteLater()

    ui = ABToolsWindow(parent=maya_win)
    maya_win.addDockWidget(QtCore.Qt.RightDockWidgetArea, ui)
    ui.show()

    return ui
