# -*- coding: utf-8 -*-
"""主窗口 — 负责窗口配置、内容区管理与布局编排"""
from PySide2 import QtWidgets, QtCore, QtGui
from shiboken2 import wrapInstance
import maya.OpenMayaUI as omui
from .. import config
from .AbWidgets.statusbar import StatusBar
from . import AbWidgets
from .top_panel import Top_Panel
from .bottom_panel import Bottom_Panel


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
    """把控件的四周边距清零（数值来自 config.Layout）"""
    value = int(config.Layout.Margin)
    widget_or_layout.setContentsMargins(value, value, value, value)


class ABToolsWindow(QtWidgets.QDockWidget):

    def __init__(self, parent=None):
        super(ABToolsWindow, self).__init__(parent)
        self.setWindowTitle(config.Name.Title)
        self.setObjectName(config.Name.Object_Name)
        self.setMinimumWidth(config.Main_Window.Min_Width)
        _clear_layout(self)
        self.setStyleSheet(config.Main_Window.Dock_Style)

        # 中央容器 [内容区 | 侧边栏]
        central = QtWidgets.QWidget()
        central.setAttribute(QtCore.Qt.WA_StyledBackground, True)
        _clear_layout(central)
        central.setStyleSheet(config.Main_Window.Central_Style.format(
            bg=config.Main_Window.Bg_Color))
        self.setWidget(central)

        layout = QtWidgets.QHBoxLayout(central)
        _clear_layout(layout)
        layout.setSpacing(int(config.Layout.Spacing))

        # 内容区
        self._content = QtWidgets.QWidget()
        self._content.setStyleSheet(config.Main_Window.Content_Style.format(
            bg=config.Main_Window.Bg_Color))
        content_layout = QtWidgets.QVBoxLayout(self._content)
        _clear_layout(content_layout)
        content_layout.setSpacing(int(config.Layout.Spacing))

        # 顶部图标横幅
        banner = QtWidgets.QLabel()
        banner.setFixedHeight(int(config.Banner.Height))
        banner.setMinimumWidth(config.Main_Window.Min_Width)
        banner.setSizePolicy(
            QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Fixed)
        banner.setMargin(int(config.Banner.Padding))
        banner.setScaledContents(True)
        banner.setAlignment(QtCore.Qt.AlignCenter)
        icon_path = config.get_icon(config.Name.Banner)
        pixmap = QtGui.QPixmap(icon_path)
        if not pixmap.isNull():
            banner.setPixmap(pixmap)
        content_layout.addWidget(banner)

        # 菜单栏
        content_layout.addWidget(AbWidgets.MenuBar())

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
        self._splitter = QtWidgets.QSplitter(QtCore.Qt.Vertical)
        self._splitter.setHandleWidth(int(config.Splitter.Handle_Width))
        self._splitter.setStyleSheet(config.Splitter.Style.format(
            color=config.Splitter.Handle_Bg_Color))

        self._splitter.addWidget(Top_Panel())
        self._splitter.addWidget(Bottom_Panel())

        # 防抖保存：拖拽停止后写入 JSON，避免高频磁盘 IO 导致 4K 屏幕卡顿
        self._save_timer = QtCore.QTimer()
        self._save_timer.setSingleShot(True)
        self._save_timer.setInterval(config.Main_Window.Save_Debounce_Ms)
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

    old = maya_win.findChild(QtWidgets.QDockWidget, config.Name.Object_Name)
    if old is not None:
        maya_win.removeDockWidget(old)
        old.deleteLater()

    ui = ABToolsWindow(parent=maya_win)
    maya_win.addDockWidget(QtCore.Qt.RightDockWidgetArea, ui)
    ui.show()
    return ui
