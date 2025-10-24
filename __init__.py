from .ws_lora_export_node import NODE_CLASS_MAPPINGS as ws_map, NODE_DISPLAY_NAME_MAPPINGS as ws_display
from .loraload import NODE_CLASS_MAPPINGS as loader_map, NODE_DISPLAY_NAME_MAPPINGS as loader_display

NODE_CLASS_MAPPINGS = {}
NODE_CLASS_MAPPINGS.update(ws_map)
NODE_CLASS_MAPPINGS.update(loader_map)

NODE_DISPLAY_NAME_MAPPINGS = {}
NODE_DISPLAY_NAME_MAPPINGS.update(ws_display)
NODE_DISPLAY_NAME_MAPPINGS.update(loader_display)
