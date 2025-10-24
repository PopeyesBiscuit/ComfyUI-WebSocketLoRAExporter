import os
import base64
import tempfile
from server import PromptServer
import safetensors.torch
from comfy.comfy_types.node_typing import IO


class WebSocketLoRAExporter:
    """
    Exports a LoRA (IO.LORA_MODEL) received from Train LoRA node,
    sends it via WebSocket, and outputs the LoRA model object itself
    along with a status message.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "lora": (IO.LORA_MODEL,),  # must match Train LoRA node output
                "send_file": ("BOOLEAN", {"default": False}),
            }
        }

    # Output: the same LoRA model object, and a string message
    RETURN_TYPES = (IO.LORA_MODEL, "STRING")
    RETURN_NAMES = ("lora", "status")
    FUNCTION = "send_lora"
    CATEGORY = "Networking"

    def send_lora(self, lora, send_file):
        if not isinstance(lora, dict):
            msg = f"❌ Invalid LoRA: expected dict, got {type(lora)}"
            print(msg)
            return (lora, msg)

        # Create a temporary safetensors file
        tmp_fd, tmp_path = tempfile.mkstemp(suffix=".safetensors", prefix="exported_lora_")
        os.close(tmp_fd)

        try:
            safetensors.torch.save_file(lora, tmp_path)
            file_name = os.path.basename(tmp_path)
            print(f"✅ LoRA saved temporarily at {tmp_path}")
        except Exception as e:
            msg = f"❌ Failed to save LoRA to safetensors: {e}"
            print(msg)
            return (lora, msg)

        # Prepare data for WebSocket broadcast
        data = {"type": "lora_export", "name": file_name, "path": tmp_path}

        if send_file:
            try:
                with open(tmp_path, "rb") as f:
                    encoded = base64.b64encode(f.read()).decode("utf-8")
                data["file_data"] = encoded
                print(f"📤 Broadcasting LoRA file '{file_name}' ({len(encoded)} base64 chars)")
            except Exception as e:
                msg = f"❌ Failed to read LoRA file for broadcast: {e}"
                print(msg)
                return (lora, msg)
        else:
            print(f"📤 Broadcasting LoRA name '{file_name}' only")

        # Send via PromptServer (WebSocket)
        try:
            PromptServer.instance.send_sync("lora_export", data)
            msg = f"✅ Exported '{file_name}' via WebSocket"
            print(msg)
        except Exception as e:
            msg = f"❌ WebSocket send failed: {e}"
            print(msg)
            return (lora, msg)

        # Reload the LoRA file to return it as IO.LORA_MODEL object again
        try:
            reloaded_lora = safetensors.torch.load_file(tmp_path)
        except Exception as e:
            msg = f"❌ Could not reload LoRA from saved file: {e}"
            print(msg)
            return (lora, msg)

        # Return the LoRA object (for chaining) and status message
        return (reloaded_lora, msg)


NODE_CLASS_MAPPINGS = {"WebSocket_LoRA_Exporter": WebSocketLoRAExporter}
NODE_DISPLAY_NAME_MAPPINGS = {"WebSocket_LoRA_Exporter": "WebSocket LoRA Exporter"}
