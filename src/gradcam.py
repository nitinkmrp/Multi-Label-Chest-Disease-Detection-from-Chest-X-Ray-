import torch
import torch.nn.functional as F
import numpy as np
import cv2
from PIL import Image

class GradCAM:
    """
    Grad-CAM: Visual Explanations from Deep Networks via Gradient-based Localization.
    Attaches hooks to target convolutional layer of DenseNet-121 to extract activations
    and gradients for class-specific heatmap generation.
    """
    def __init__(self, model, target_layer=None):
        self.model = model
        self.model.eval()

        # Automatically resolve target convolutional layer based on backbone type
        if target_layer is not None:
            self.target_layer = target_layer
        elif hasattr(self.model, 'backbone') and hasattr(self.model.backbone, 'conv_head'):
            # EfficientNet-B4 last conv layer
            self.target_layer = self.model.backbone.conv_head
        elif hasattr(self.model, 'densenet') and hasattr(self.model.densenet, 'features'):
            # DenseNet-121 last conv block
            self.target_layer = self.model.densenet.features
        else:
            # General fallback: search for last Conv2d layer
            last_conv = None
            for module in self.model.modules():
                if isinstance(module, torch.nn.Conv2d):
                    last_conv = module
            self.target_layer = last_conv

    def generate_heatmap(self, input_tensor, target_class_idx):
        """
        Generates normalized Grad-CAM heatmap array [0,1] for target_class_idx.
        Uses temporary per-call hooks so that each disease's gradients/activations
        are captured independently — avoids shared-state overwrite across the loop.
        """
        local = {"gradients": None, "activations": None}

        def fwd_hook(module, inp, output):
            local["activations"] = output.detach().clone()

        def bwd_hook(module, grad_input, grad_output):
            local["gradients"] = grad_output[0].detach().clone()

        # Register temporary hooks only for this call
        fwd_handle = self.target_layer.register_forward_hook(fwd_hook)
        bwd_handle = self.target_layer.register_full_backward_hook(bwd_hook)

        try:
            self.model.zero_grad()

            inp = input_tensor.clone().detach().requires_grad_(True)
            logits = self.model(inp)

            # Backprop only through the target class score
            score = logits[0, target_class_idx]
            score.backward()

            gradients  = local["gradients"]    # [1, C, H, W]
            activations = local["activations"] # [1, C, H, W]

            if gradients is None or activations is None:
                raise ValueError(
                    f"Hooks did not fire for class {target_class_idx}. "
                    "Check target_layer is correct."
                )

            # Global Average Pool gradients → channel weights [C, 1, 1]
            weights = gradients[0].mean(dim=(1, 2), keepdim=True)

            # Weighted sum of activation maps → [H, W]
            cam = (weights * activations[0]).sum(dim=0)

            # ReLU: keep only positive contributions
            cam = F.relu(cam)

            cam_np = cam.cpu().numpy()
            max_val = cam_np.max()
            cam_np = cam_np / max_val if max_val > 0 else np.zeros_like(cam_np)

            return cam_np

        finally:
            fwd_handle.remove()
            bwd_handle.remove()

    def overlay_heatmap(self, original_pil_img, cam_map, alpha=0.4, colormap=cv2.COLORMAP_JET):
        """
        Overlays 2D CAM heatmap on top of original PIL image.
        Returns:
            overlay_pil: PIL.Image with colored heatmap overlay
            heatmap_pil: PIL.Image standalone heatmap
        """
        img_np = np.array(original_pil_img)
        if len(img_np.shape) == 2:
            img_np = cv2.cvtColor(img_np, cv2.COLOR_GRAY2RGB)
        elif img_np.shape[2] == 4:
            img_np = cv2.cvtColor(img_np, cv2.COLOR_RGBA2RGB)

        h, w, _ = img_np.shape

        resized_cam     = cv2.resize(cam_map, (w, h))
        heatmap_uint8   = np.uint8(255 * resized_cam)
        colored_heatmap = cv2.applyColorMap(heatmap_uint8, colormap)
        colored_rgb     = cv2.cvtColor(colored_heatmap, cv2.COLOR_BGR2RGB)

        overlay = cv2.addWeighted(img_np, 1 - alpha, colored_rgb, alpha, 0)

        return Image.fromarray(overlay), Image.fromarray(colored_rgb)
