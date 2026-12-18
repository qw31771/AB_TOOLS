# -*- coding: utf-8 -*-
import maya.cmds as cmds
import maya.mel as mel
from . import config # 导入配置接口
from . import eventManager # 导入事件管理器



def setup_plugin():
    print(config.Text.Installing)

    # 触发插件初始化事件
    event_manager = eventManager.EventManager()
    event_manager.emit(eventManager.PLUGIN_INITIALIZED, config.Name.Title)

    # 批处理模式没有工具架/状态栏，直接跳过界面初始化
    if cmds.about(batch=True):
        print(config.Text.Batch_Skip)
        return

    shelf_name = config.Name.Shelf_Name
    shlf_icon = config.Name.Shelf_Icon
    ann_show = config.Name.Title
    gShelfTopLevel = mel.eval("$tmpVar=$gShelfTopLevel")

    # 删除旧工具架（开发阶段每次重建）
    if cmds.shelfLayout(shelf_name, exists=True):
        cmds.deleteUI(shelf_name)

    # 创建工具架
    cmds.setParent(gShelfTopLevel)
    cmds.shelfLayout(shelf_name)
    cmds.shelfButton(
        image1=config.Ui.Shelf_Icon,
        ann=ann_show,
        command=config.Name.Launch_Command,
        annotation=config.Text.Shelf_Annotation,
    )
    # 白色分隔符
    cmds.shelfButton(
        image1=config.Ui.White,
        command="",
        annotation="",
    )

    # 删除旧图标按钮
    try:
        if cmds.iconTextButton(shlf_icon, ex=1, q=1):
            cmds.deleteUI(shlf_icon)
    except Exception:
        pass

    # 创建图标按钮（状态栏父级缺失时降级为警告，不打断后续流程）
    parent = None
    try:
        parent = cmds.iconTextButton(config.Name.Status_Field, q=1, p=1)
    except Exception:
        parent = None
    if parent:
        try:
            cmds.iconTextButton(shlf_icon,
                i=config.Ui.Menu_Icon,
                hi=config.Ui.Menu_Icon,
                ann=ann_show,
                command=config.Name.Launch_Command,
                p=parent
            )
        except Exception as e:
            cmds.warning(config.Text.Status_Button_Failed.format(error=e))
    else:
        cmds.warning(config.Text.Status_Field_Missing)

    # 切换到当前工具架
    cmds.shelfTabLayout(gShelfTopLevel, edit=True, selectTab=shelf_name)
