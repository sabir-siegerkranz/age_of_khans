"""Cycles на видеокарте (Metal). В сцене, перед рендером:
import os, sys; sys.path.insert(0, os.path.expanduser('~/Desktop/Khanates_project/khanates-team/tools')); import metal; metal.vklyuchi()
METAL=0 в окружении — считать по-старому, процессором."""
import os
import bpy
def vklyuchi(sc=None):
    sc = sc or bpy.context.scene
    if os.environ.get('METAL', '1') == '0': sc.cycles.device = 'CPU'; return False
    try:
        p = bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type = 'METAL'; p.get_devices(); g = [d for d in p.devices if d.type == 'METAL']
        for d in p.devices: d.use = d.type == 'METAL'
    except Exception as e: print('METAL нет:', e, flush=True); g = []
    sc.cycles.device = 'GPU' if g else 'CPU'; print('METAL', [d.name for d in g], flush=True); return bool(g)
