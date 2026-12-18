# -*- coding: utf-8 -*-
from . import config_data


class Name:
    """通用名称常量"""
    TITLE: str = "AB Tools"
    OBJECT_NAME: str = "ABToolsWorkspaceControl"
    SHELF_NAME: str = "AB_TOOLS"
    SHELF_ICON: str = "AB_TOOLS_ICONS"
    BANNER: str = "ab_title"
    LAUNCH_COMMAND: str = "import ab_tools; ab_tools.run()"
    STATUS_FIELD: str = "statusFieldButton"
    WINDOW_ID: str = "main_window"

class UI:
    """图标资源"""
    SHELF_iCON = config_data.fetch_icon_path('ab_shelf_base')
    SHELF_iCON_HiGH = config_data.fetch_icon_path('ab_shelf_base')
    MENU_ICON = config_data.fetch_icon_path('ab_base')
    MENU_ICON_HIGH = config_data.fetch_icon_path('ab_high')
    _WHITE = config_data.fetch_icon_path('white_separator1')

class General:
    """通用尺寸（工具架 / 分隔符）"""
    BTN: float = config_data.get_px(32)    # 按钮尺寸
    CELL: float = config_data.get_px(34)   # 工具架单元格
    SEP: float = config_data.get_px(2)     # 分隔符宽度


class Layout:
    """通用布局数值"""
    MARGIN: float = 0
    SPACING: float = 0
    MIN_SIZE: float = 0


class MainWindow:
    """主窗口 (main_window.py)"""
    # 偏好 scope/key
    PREFS_SCOPE: str = "window"
    KEY_SPLITTER_TOP: str = "splitter_top"
    KEY_SPLITTER_BOTTOM: str = "splitter_bottom"

    MIN_WIDTH: float = config_data.get_px(310)                      # 窗口最小宽度
    BANNER_HEIGHT: float = config_data.get_px(80)                   # 顶部图标栏高度
    BANNER_PADDING: float = config_data.get_px(0)                   # 图标栏内边距
    TOOLBAR_HEIGHT: float = config_data.get_px(50)                  # 按钮栏高度
    TOOLBAR_BG: str = "rgb(40, 40, 40)"                             # 按钮栏背景色
    TOOLBAR_BTN_HOVER: str = "rgb(70, 70, 70)"                     # 按钮栏按钮悬停色
    FOOTER_HEIGHT: float = config_data.get_px(50)                   # 底部栏高度
    FOOTER_TEXT: str = "rgb(200, 200, 200)"                         # 底部文字色
    SPLITTER_HANDLE: str = "rgb(196, 196, 196)"                     # 分割条颜色
    SPLITTER_HANDLE_WIDTH: float = config_data.get_px(5)            # 分割条宽度
    SPLITTER_TOP = config_data.get_px(250)                          # 上方面板高度（DPI）
    SPLITTER_BOTTOM = config_data.get_px(250)                       # 下方面板高度（DPI）
    FOOTER_FONT_SIZE: float = config_data.get_px(15)                # 底部文字大小
    FOOTER_BORDER: str = "rgb(218, 189, 163)"                       # 底部描边色
    BG_COLOR: str = "rgb(34, 34, 34)"                               # 背景色
    TOP_BG_COLOR: str = "rgb(34, 34, 34)"                               # 上半背景色
    BOTTOM_BG_COLOR: str = "rgb(70, 70, 70)"                               # 下半背景色

    SAVE_DEBOUNCE_MS: int = 200                                     # 分割条保存防抖
    DOCK_STYLE: str = (
        "QDockWidget { padding: 0px; margin: 0px; }"
        "QDockWidget::title { padding: 0px; margin: 0px; }")
    CENTRAL_STYLE: str = "background-color: {bg}; margin: 0px; padding: 0px;"
    CONTENT_STYLE: str = "background-color: {bg};"
    TOP_STYLE: str = "background-color: {color};"
    BOTTOM_STYLE: str = "background-color: {color};"
    SPLITTER_STYLE: str = "QSplitter::handle {{ background-color: {color}; }}"


class Sidebar:
    """侧边栏 (sidebar.py)"""
    GRAB_WIDTH: float = config_data.get_px(3)          # 抓取条宽度
    COLLAPSED_WIDTH: float = config_data.get_px(10)    # 收起态宽度
    BG_COLOR: str = "rgb(255, 144, 41)"                # 正常态背景
    COLLAPSED_BG_COLOR: str = "rgb(255, 85, 18)"       # 收起态背景
    HOVER_SCALE: int = 2                               # 悬停宽度倍数
    MAX_WIDTH: float = 16777215                        # 展开态最大宽度
    TIP_COLLAPSE: str = "点击缩小窗口"
    TIP_EXPAND: str = "点击还原窗口"


class ToolBar:
    """按钮栏 (toolbar.py)"""
    MARGIN: float = config_data.get_px(6)
    SPACING: float = config_data.get_px(4)
    BTN_PADDING: str = "4px 12px"
    BTN_RADIUS: float = config_data.get_px(3)
    BTN_FONT_SIZE: float = config_data.get_px(12)
    BTN_TEXT: str = MainWindow.FOOTER_TEXT
    BTN_STYLE: str = (
        "QPushButton {{ background-color: transparent;"
        " color: {text}; border: none; padding: {padding};"
        " font-size: {font}px; }}"
        "QPushButton:hover {{ background-color: {hover};"
        " border-radius: {radius}px; }}")


class ToolPanel:
    """工具面板 (tool_panel.py)"""
    TOOL_ROW_H: float = config_data.get_px(22)     # 工具项行高
    CATEGORY_ROW_H: float = config_data.get_px(44) # 分类项行高
    BG: str = "rgb(200, 200, 200)"                 # 面板背景
    TEXT: str = "rgb(34, 34, 34)"                  # 文字色
    SELECTED_BG: str = "rgb(160, 160, 160)"        # 工具项选中
    CATEGORY_BG: str = "rgb(200, 200, 200)"        # 分类未选中背景
    CATEGORY_SELECTED_BG: str = "rgb(255, 255, 255)"  # 分类选中背景
    CATEGORY_TEXT: str = "rgb(34, 34, 34)"         # 分类文字色


class Menu:
    """右键菜单 (共用)"""
    BG: str = "rgb(200, 200, 200)"          # 菜单背景
    TEXT: str = "rgb(34, 34, 34)"           # 文字色
    HOVER_BG: str = "rgb(160, 160, 160)"    # 悬停高亮


class StatusBar:
    """状态栏 (statusbar.py)"""
    IDLE_TEXT: str = "·············"
    PROGRESS_MIN: int = 0
    PROGRESS_MAX: int = 100
    BORDER_WIDTH: int = 1
    WIDGET_STYLE: str = (
        "background-color: {bg}; color: {text};"
        "border-top: {border}px solid {border_color};")
    LABEL_STYLE: str = "font-size: {size}px; font-weight: bold;"


class Text:
    """提示与告警文案"""
    INSTALLING: str = "正在安装 AB Tools 插件..."
    BATCH_SKIP: str = "AB Tools: batch 模式，跳过工具架创建"
    SHELF_ANNOTATION: str = "点击打开AB Tools主界面"
    STATUS_FIELD_MISSING: str = "AB Tools 未找到 Maya 状态栏，跳过状态栏按钮"
    STATUS_BUTTON_FAILED: str = "AB Tools 状态栏按钮创建失败: {error}"




def px(value: float) -> float:
    """DPI 自适应缩放"""
    return config_data.get_px(value)


def get_icon(name: str) -> str:
    """获取图标绝对路径"""
    return config_data.fetch_icon_path(name)


def load_splitter_sizes():
    """从偏好中加载分割条尺寸（模块加载完成后调用）

    Returns:
        [int, int]: [上方高度, 下方高度]，无保存记录时返回 DPI 默认值
    """
    from .. import preferences
    top = preferences.get(MainWindow.PREFS_SCOPE, MainWindow.KEY_SPLITTER_TOP)
    bot = preferences.get(MainWindow.PREFS_SCOPE, MainWindow.KEY_SPLITTER_BOTTOM)
    if top is not None and bot is not None:
        return [int(top), int(bot)]
    return [int(MainWindow.SPLITTER_TOP), int(MainWindow.SPLITTER_BOTTOM)]


def save_splitter_sizes(sizes: list):
    """保存分割条尺寸"""
    from .. import preferences
    preferences.set(MainWindow.PREFS_SCOPE, MainWindow.KEY_SPLITTER_TOP, sizes[0])
    preferences.set(MainWindow.PREFS_SCOPE, MainWindow.KEY_SPLITTER_BOTTOM, sizes[1])
