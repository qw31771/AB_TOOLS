# -*- coding: utf-8 -*-
"""全局状态栏单例 — 自建底部控件，管理状态文字和进度条"""
from PySide2 import QtWidgets, QtCore
from ..Abqt import is_alive
from ... import config


class StatusBar:
    """全局状态栏（单例）

    自动创建底部控件，调用 .widget 获取 QWidget 加入布局。
    通过 set_status / set_progress 更新。
    """

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._reset()
        return cls._instance

    # ---- 生命周期 ----

    def _reset(self):
        """清空控件引用"""
        self._widget = None
        self._label = None
        self._bar = None

    def _ensure(self):
        """控件不存在或已被父窗口销毁时重建（无 QApplication 时跳过）"""
        if QtWidgets.QApplication.instance() is None:
            return
        if not is_alive(self._widget):
            self._build()

    # ---- 构建 ----

    def _build(self):
        w = QtWidgets.QWidget()
        w.setFixedHeight(int(config.MainWindow.FOOTER_HEIGHT))
        w.setStyleSheet(config.StatusBar.WIDGET_STYLE.format(
            bg=config.MainWindow.BG_COLOR,
            text=config.MainWindow.FOOTER_TEXT,
            border=config.StatusBar.BORDER_WIDTH,
            border_color=config.MainWindow.FOOTER_BORDER))

        layout = QtWidgets.QVBoxLayout(w)
        layout.setContentsMargins(
            int(config.Layout.MARGIN), int(config.Layout.MARGIN),
            int(config.Layout.MARGIN), int(config.Layout.MARGIN))
        layout.setSpacing(int(config.Layout.SPACING))

        self._label = QtWidgets.QLabel(config.StatusBar.IDLE_TEXT)
        self._label.setAlignment(QtCore.Qt.AlignLeft | QtCore.Qt.AlignVCenter)
        self._label.setStyleSheet(config.StatusBar.LABEL_STYLE.format(
            size=int(config.MainWindow.FOOTER_FONT_SIZE)))
        layout.addWidget(self._label)

        self._bar = QtWidgets.QProgressBar()
        self._bar.setRange(config.StatusBar.PROGRESS_MIN,
                           config.StatusBar.PROGRESS_MAX)
        self._bar.setValue(config.StatusBar.PROGRESS_MIN)
        self._bar.setTextVisible(False)
        layout.addWidget(self._bar)

        self._widget = w

    # ---- 公开 ----

    @property
    def widget(self):
        """获取状态栏 QWidget，供 main_window 加入布局"""
        self._ensure()
        return self._widget

    def release(self):
        """窗口关闭时释放控件引用，避免单例持有已销毁对象"""
        self._reset()

    def set_status(self, text: str):
        """设置状态文字"""
        self._ensure()
        if self._label is not None:
            self._label.setText(str(text))

    def set_progress(self, value: int):
        """设置进度值 (0-100)"""
        self._ensure()
        if self._bar is None:
            return
        low = config.StatusBar.PROGRESS_MIN
        high = config.StatusBar.PROGRESS_MAX
        self._bar.setValue(max(low, min(high, int(value))))
