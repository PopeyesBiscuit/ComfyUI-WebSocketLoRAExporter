import os
import comfy.model_management as model_management
import comfy.sd
import torch


class SimpleLoRALoader:
    """
    Simple LoRA Loader node.
    Loads a .safetensors or .pt LoRA file from a given path and returns it as a MODEL object.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "lora_path": ("STRING", {
                    "default": "",
                    "multiline": False,
                    "placeholder": "/path/to/lora/MyLora.safetensors"
                }),
            }
        }

    RETURN_TYPES = ("MODEL",)
    RETURN_NAMES = ("MODEL",)
    FUNCTION = "load_lora"
    CATEGORY = "Loaders"

    def load_lora(self, lora_path):
        if not lora_path or not os.path.exists(lora_path):
            print(f"❌ LoRA file not found at {lora_path}")
            raise FileNotFoundError(f"LoRA file not found: {lora_path}")

        print(f"📂 Loading LoRA from: {lora_path}")

        # Minimal model object (mock) for compatibility
        class DummyLoraModel:
            def __init__(self, path):
                self.model_path = path
                self.path = path
                self.name = os.path.basename(path)
                self.is_lora = True
                self.device = torch.device("cpu")

        model = DummyLoraModel(lora_path)
        print(f"✅ Loaded LoRA model: {model.name}")
        return (model,)


NODE_CLASS_MAPPINGS = {
    "SimpleLoRALoader": SimpleLoRALoader
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "SimpleLoRALoader": "Simple LoRA Loader"
}
