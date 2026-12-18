# -*- coding: utf-8 -*-
import os
import shutil
import sys
import maya.cmds as cmds

# 自启动脚本读写常量（安装器需在包导入前可用，因此不依赖 config）
_ENCODINGS = ("utf-8-sig", "utf-8", "gbk")
_BOM = b"\xef\xbb\xbf"
_BOM_ENCODING = "utf-8-sig"
_BACKUP_SUFFIX = ".ab_bak"
_FILE_ENCODING = "utf-8"
_SCRIPTS_SUBDIR = "scripts"
_USER_SETUP_NAME = "userSetup.py"
_MARKER = "#[ AB TOOLS ]"
_PLUGIN_IMPORT = "import ab_tools"
_PLUGIN_PATTERN = r'(plugin_dir\s*=\s*[\"\'])([^\"\']+)([\"\'])'
_INVIEW_POS = "midCenterTop"

# 安装过程提示文案
_MSG_CREATED = "[AB Tools] 创建新的自启动脚本"
_MSG_CREATE_OK = "[AB Tools] 自启动脚本创建成功"
_MSG_APPEND = "[AB Tools] 自启动脚本存在，但未包含AB Tools代码，正在追加"
_MSG_MOVED = "[AB Tools] 插件目录已变更，正在更新路径"
_MSG_MOVED_OK = "[AB Tools] 插件目录更新成功"
_MSG_NO_PATTERN = "[AB Tools] 警告：未找到 plugin_dir 赋值语句，但包含 import ab_tools"
_MSG_INSTALL_OK = "<hl>AB Tools</hl> 安装成功！请点击上方AB_TOOLS工具架。"
_MSG_INSTALL_FAILED = "AB Tools 安装失败，请查看脚本编辑器获取详细信息: {error}"
_MSG_SETUP_FAILED = "AB Tools 自启动脚本配置失败，请查看脚本编辑器。"


def onMayaDroppedPythonFile(*args, **kwargs):
    """
    Maya 拖拽安装入口函数
    """
    # 获取当前 install.py 所在的绝对路径
    current_dir = os.path.dirname(os.path.abspath(__file__))

    # 将插件根目录添加到 Maya 的环境变量中 (如果不存在的话)
    if current_dir not in sys.path:
        sys.path.insert(0, current_dir)

    # 设置自启动脚本（失败也不阻断插件加载）
    try:
        setup_user_script(current_dir)
    except Exception:
        import traceback
        traceback.print_exc()
        cmds.warning(_MSG_SETUP_FAILED)

    # 导入插件并执行初始化动作
    try:
        import ab_tools
        import importlib
        importlib.reload(ab_tools)  # 保证每次拖拽都能热更新，方便开发

        # 触发初始化
        ab_tools.init()

        # 提示用户安装成功
        cmds.inViewMessage(amg=_MSG_INSTALL_OK, pos=_INVIEW_POS, fade=True)
    except Exception as e:
        import traceback
        traceback.print_exc()
        cmds.warning(_MSG_INSTALL_FAILED.format(error=e))


def setup_user_script(plugin_dir):
    """
    设置 Maya 自启动脚本，确保每次启动 Maya 时插件都能自动加载
    """
    import re

    # 获取 Maya 用户脚本目录
    user_script_dir = os.path.join(cmds.internalVar(uad=1), _SCRIPTS_SUBDIR)

    # 定义自启动脚本的路径
    user_script_path = os.path.join(user_script_dir, _USER_SETUP_NAME)

    # 定义要添加到 userSetup.py 中的代码
    init_code = f"""{_MARKER}
import maya.cmds as cmds
import sys
import maya.utils as utils
plugin_dir = "{plugin_dir}"
if plugin_dir not in sys.path:
    sys.path.append(plugin_dir)
    
def startup_entry():
    import ab_tools
    ab_tools.init()

utils.executeDeferred(startup_entry)
"""

    # 如果 userSetup.py 不存在，则创建并写入代码
    if not os.path.exists(user_script_path):
        print(_MSG_CREATED)
        _write_text(user_script_path, init_code, _FILE_ENCODING)
        print(_MSG_CREATE_OK)
        return

    # 如果 userSetup.py 已存在，按 BOM/编码探测读取（写回时保持原编码）
    content, encoding = _read_text(user_script_path, _ENCODINGS)

    if _PLUGIN_IMPORT not in content:
        print(_MSG_APPEND)
        _backup(user_script_path, _BACKUP_SUFFIX)
        _write_text(user_script_path, content.rstrip() + "\n\n" + init_code, encoding)
        return

    # 如果已包含 AB Tools 代码，检查 plugin_dir 路径是否需要更新
    match = re.search(_PLUGIN_PATTERN, content)

    if match:
        old_path = match.group(2)

        # 标准化路径进行比较（处理路径分隔符和大小写差异）
        norm_old_path = os.path.normpath(old_path).lower()
        norm_new_path = os.path.normpath(plugin_dir).lower()

        if norm_old_path != norm_new_path:
            print(_MSG_MOVED)
            # 替换路径部分，保持引号类型不变
            new_content = content[:match.start(2)] + plugin_dir + content[match.end(2):]
            _backup(user_script_path, _BACKUP_SUFFIX)
            _write_text(user_script_path, new_content, encoding)
            print(_MSG_MOVED_OK)
    else:
        print(_MSG_NO_PATTERN)


def _read_text(path, encodings):
    """按 BOM / 候选编码读取文本，返回 (内容, 实际编码)

    先看 BOM 再依次尝试候选编码，保证 BOM 与无 BOM 文件写回时都保持原有
    编码，不会重复插入 BOM，也不会因 GBK 文件而抛 UnicodeDecodeError。
    """
    with open(path, "rb") as f:
        raw = f.read()

    if raw.startswith(_BOM):
        return raw.decode(_BOM_ENCODING), _BOM_ENCODING

    candidates = [enc for enc in encodings if enc != _BOM_ENCODING]
    for encoding in candidates:
        try:
            return raw.decode(encoding), encoding
        except UnicodeDecodeError:
            continue
    fallback = candidates[-1]
    return raw.decode(fallback, errors="replace"), fallback


def _write_text(path, text, encoding):
    """按指定编码写入文本"""
    with open(path, "w", encoding=encoding, newline="\n") as f:
        f.write(text)


def _backup(path, suffix):
    """修改前备份原文件，避免编码/正则误判导致不可逆损坏"""
    if os.path.exists(path):
        shutil.copy2(path, path + suffix)
