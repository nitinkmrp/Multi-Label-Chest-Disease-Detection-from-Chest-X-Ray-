import os
import sys

# Ensure src is in python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.trainer import train_and_evaluate
from src.dataset import render_synthetic_xray
from src.config import SAMPLE_DIR

def generate_sample_xrays():
    """Generates realistic sample chest X-ray images for immediate GUI testing."""
    print("[+] Generating sample clinical chest X-rays in static/samples...")
    samples_def = [
        {"name": "sample_normal.jpg", "labels": [0, 0, 0, 0, 0, 0], "desc": "Normal Healthy Chest X-Ray"},
        {"name": "sample_cardiomegaly_effusion.jpg", "labels": [0, 1, 1, 0, 0, 0], "desc": "Cardiomegaly + Pleural Effusion"},
        {"name": "sample_pneumonia_infiltration.jpg", "labels": [0, 0, 0, 1, 0, 1], "desc": "Acute Pneumonia + Infiltration"},
        {"name": "sample_mass_atelectasis.jpg", "labels": [1, 0, 0, 0, 1, 0], "desc": "Thoracic Mass + Atelectasis"}
    ]
    
    for item in samples_def:
        img = render_synthetic_xray(item["labels"], size=(512, 512))
        save_path = os.path.join(SAMPLE_DIR, item["name"])
        img.save(save_path, quality=95)
        print(f"  -> Created {item['name']} ({item['desc']})")

if __name__ == "__main__":
    generate_sample_xrays()
    print("\n[+] Starting Multi-Label Model Fine-tuning...")
    train_and_evaluate(num_samples=250, epochs=3)
