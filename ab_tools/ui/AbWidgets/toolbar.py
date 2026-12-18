# -*- coding: utf-8 -*-
"""按钮栏 — 横幅下方放置工具按钮的横条容器"""
from PySide2 import QtWidgets, QtCore, QtGui
from ... import config


class ToolBar(QtWidgets.QWidget):
    """按钮栏 — 固定高度横条，存放操作按钮

    用法:
        bar = ToolBar()
        bar.add_button("刷新", callback, icon_path)
        main_layout.addWidget(bar)
    """

    def __init__(self, parent=None):
        super(ToolBar, self).__init__(parent)
        self.setFixedHeight(int(config.MainWindow.TOOLBAR_HEIGHT))
        self.setStyleSheet(
            f"background-color: {config.MainWindow.TOOLBAR_BG};")

        self._layout = QtWidgets.QHBoxLayout(self)
        margin = int(config.ToolBar.MARGIN)
        edge = int(config.Layout.MARGIN)
        self._layout.setContentsMargins(margin, edge, margin, edge)
        self._layout.setSpacing(int(config.ToolBar.SPACING))
        self._layout.addStretch()

    def add_button(self, label, callback=None, icon_path=None):
        """添加按钮到按钮栏（插入到右对齐弹簧之前）

        Args:
            label (str): 按钮文字
            callback (callable): 点击回调
            icon_path (str|None): 可选图标路径

        Returns:
            QPushButton: 创建的按钮实例
        """
        btn = QtWidgets.QPushButton(label)
        btn.setCursor(QtCore.Qt.PointingHandCursor)
        btn.setStyleSheet(config.ToolBar.BTN_STYLE.format(
            text=config.ToolBar.BTN_TEXT,
            padding=config.ToolBar.BTN_PADDING,
            font=int(config.ToolBar.BTN_FONT_SIZE),
            hover=config.MainWindow.TOOLBAR_BTN_HOVER,
            radius=int(config.ToolBar.BTN_RADIUS)))
        if icon_path:
            btn.setIcon(QtGui.QIcon(icon_path))
        if callback:
            btn.clicked.connect(callback)

        # 插入到 stretch 之前（右对齐）
        self._layout.insertWidget(self._layout.count() - 1, btn)
        return btn

    def add_stretch(self):
        """在末尾追加弹簧"""
        self._layout.addStretch()
