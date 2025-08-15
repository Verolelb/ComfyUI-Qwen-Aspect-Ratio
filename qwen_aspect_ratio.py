# Qwen Aspect Ratio Selector - avec sortie latent
# Place ce fichier dans ComfyUI/custom_nodes/

import torch
from comfy.model_management import get_torch_device

class QwenAspectRatioLatent:
    def __init__(self):
        self.ratios = {
            "1:1 (Perfect Square)": (1, 1),
            "2:3 (Classic Portrait)": (2, 3),
            "3:4 (Golden Ratio)": (3, 4),
            "3:5 (Elegant Vertical)": (3, 5),
            "4:5 (Artistic Frame)": (4, 5),
            "5:7 (Balanced Portrait)": (5, 7),
            "5:8 (Tall Portrait)": (5, 8),
            "7:9 (Modern Portrait)": (7, 9),
            "9:16 (Slim Vertical)": (9, 16),
            "9:19 (Tall Slim)": (9, 19),
            "9:21 (Ultra Tall)": (9, 21),
            "9:32 (Skyline)": (9, 32),
            "3:2 (Golden Landscape)": (3, 2),
            "4:3 (Classic Landscape)": (4, 3),
            "5:3 (Wide Horizon)": (5, 3),
            "5:4 (Balanced Frame)": (5, 4),
            "7:5 (Elegant Landscape)": (7, 5),
            "8:5 (Cinematic View)": (8, 5),
            "9:7 (Artful Horizon)": (9, 7),
            "16:9 (Panorama)": (16, 9),
            "19:9 (Cinematic Ultrawide)": (19, 9),
            "21:9 (Epic Ultrawide)": (21, 9),
            "32:9 (Extreme Ultrawide)": (32, 9),
        }

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "aspect_ratio": (list(cls().ratios.keys()),),
                "scale_percent": ("INT", {"default": 100, "min": 10, "max": 500, "step": 10}),
                "batch_size": ("INT", {"default": 1, "min": 1, "max": 64}),
            }
        }

    RETURN_TYPES = ("INT", "INT", "LATENT")
    RETURN_NAMES = ("width", "height", "latent")
    FUNCTION = "make_latent"
    CATEGORY = "Qwen Utils"

    def make_latent(self, aspect_ratio, scale_percent, batch_size):
        base_long = 1328  # côté long par défaut Qwen
        ratio_w, ratio_h = self.ratios[aspect_ratio]

        # Calcul dimensions selon ratio
        if ratio_w >= ratio_h:
            width = base_long
            height = int(base_long * ratio_h / ratio_w)
        else:
            height = base_long
            width = int(base_long * ratio_w / ratio_h)

        # Application du scale %
        width = int(width * scale_percent / 100)
        height = int(height * scale_percent / 100)

        # Création du latent vide
        latent = torch.zeros(
            [batch_size, 4, height // 8, width // 8],
            device=get_torch_device()
        )

        return (width, height, {"samples": latent})


NODE_CLASS_MAPPINGS = {
    "QwenAspectRatioLatent": QwenAspectRatioLatent
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "QwenAspectRatioLatent": "Qwen Aspect Ratio Selector (Latent)"
}
