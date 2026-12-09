import os
import io
import base64
import torch
import numpy as np
from PIL import Image

from src.config import DISEASE_CLASSES, DISEASE_METADATA, MODEL_PATH, DEFAULT_THRESHOLD
from src.model import get_model
from src.dataset import get_default_transforms
from src.gradcam import GradCAM

class InferenceEngine:
    """
    Inference Engine for Single Image Multi-Label Disease Prediction and Grad-CAM Explainability.
    """
    def __init__(self, model_path=MODEL_PATH):
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.model = get_model(num_classes=len(DISEASE_CLASSES), pretrained=False)
        
        if os.path.exists(model_path):
            try:
                self.model.load_state_dict(torch.load(model_path, map_location=self.device))
                print(f"[+] Loaded fine-tuned weights from {model_path}")
            except Exception as e:
                print(f"[!] Warning: Could not load weights ({e}). Initializing model.")
        else:
            print(f"[!] Model path {model_path} not found. Running with default initialized backbone.")

        self.model.to(self.device)
        self.model.eval()
        self.transforms = get_default_transforms()
        self.gradcam = GradCAM(self.model)

    def predict_image(self, pil_image, threshold=DEFAULT_THRESHOLD):
        """
        Runs multi-label prediction and generates Grad-CAM heatmaps for all target diseases.
        Returns detailed predictions and base64-encoded visual explainability heatmaps.
        """
        # Ensure RGB format
        if pil_image.mode != "RGB":
            pil_image = pil_image.convert("RGB")

        # Transform image for PyTorch model
        if hasattr(self.transforms, '__call__') and getattr(self.transforms, '__class__', None).__name__ == 'Compose' and 'albumentations' in type(self.transforms).__module__:
            image_np = np.array(pil_image)
            augmented = self.transforms(image=image_np)
            input_tensor = augmented["image"].unsqueeze(0).to(self.device)
        else:
            try:
                image_np = np.array(pil_image)
                augmented = self.transforms(image=image_np)
                input_tensor = augmented["image"].unsqueeze(0).to(self.device)
            except (TypeError, KeyError):
                input_tensor = self.transforms(pil_image).unsqueeze(0).to(self.device)

        # Forward pass
        with torch.no_grad():
            logits = self.model(input_tensor)
            probs = torch.sigmoid(logits)[0].cpu().numpy()

        # Build prediction payload
        results = []
        gradcam_results = {}

        for i, disease in enumerate(DISEASE_CLASSES):
            prob = float(probs[i])
            is_positive = prob >= threshold
            
            meta = DISEASE_METADATA.get(disease, {
                "full_name": disease,
                "description": "Thoracic abnormality",
                "urgency": "Moderate",
                "recommendation": "Clinical consultation recommended."
            })

            risk_level = "High" if prob >= 0.70 else ("Moderate" if prob >= 0.40 else "Low")

            results.append({
                "disease": disease,
                "full_name": meta["full_name"],
                "probability": round(prob, 4),
                "confidence_percent": round(prob * 100, 1),
                "is_detected": is_positive,
                "urgency": meta["urgency"],
                "risk_level": risk_level,
                "description": meta["description"],
                "recommendation": meta["recommendation"]
            })

            # Generate Grad-CAM map for this disease
            try:
                cam_map = self.gradcam.generate_heatmap(input_tensor, target_class_idx=i)
                overlay_pil, heatmap_pil = self.gradcam.overlay_heatmap(pil_image, cam_map, alpha=0.45)

                gradcam_results[disease] = {
                    "overlay_b64": self._pil_to_base64(overlay_pil),
                    "heatmap_b64": self._pil_to_base64(heatmap_pil)
                }
            except Exception as e:
                print(f"[!] Error generating Grad-CAM for {disease}: {e}")
                gradcam_results[disease] = {
                    "overlay_b64": self._pil_to_base64(pil_image),
                    "heatmap_b64": self._pil_to_base64(pil_image)
                }

        # Sort predictions by highest probability
        results.sort(key=lambda x: x["probability"], reverse=True)

        return {
            "predictions": results,
            "gradcam": gradcam_results,
            "threshold_used": threshold,
            "positive_count": sum(1 for r in results if r["is_detected"])
        }

    def _pil_to_base64(self, img, format="PNG"):
        buffer = io.BytesIO()
        img.save(buffer, format=format)
        encoded = base64.b64encode(buffer.getvalue()).decode("utf-8")
        return f"data:image/{format.lower()};base64,{encoded}"
