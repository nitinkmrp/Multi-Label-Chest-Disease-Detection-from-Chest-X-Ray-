import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, ConnectionPatch, Arrow

def create_architecture_diagram(output_path="docs/model_architecture.png"):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    # 16:9 high resolution figure
    fig = plt.figure(figsize=(18, 10), dpi=300, facecolor='#0B132B')
    ax = fig.add_subplot(111)
    ax.set_facecolor('#0B132B')
    ax.set_xlim(0, 18)
    ax.set_ylim(0, 10)
    ax.axis('off')

    # Color Palette
    C_HEADER = '#48CAE4'
    C_BG_CARD = '#1C2541'
    C_CARD_BORDER = '#3A506B'
    C_ACCENT_BLUE = '#0077B6'
    C_ACCENT_CYAN = '#00B4D8'
    C_ACCENT_TEAL = '#06D6A0'
    C_ACCENT_ORANGE = '#F77F00'
    C_ACCENT_PURPLE = '#7209B7'
    C_ACCENT_RED = '#EF476F'
    C_TEXT_WHITE = '#FFFFFF'
    C_TEXT_MUTED = '#90E0EF'
    C_TEXT_DIM = '#A0AAB2'

    # Title & Subtitle Banner
    ax.text(9, 9.45, "MULTI-LABEL CHEST DISEASE DETECTION — SYSTEM ARCHITECTURE", 
            fontsize=18, fontweight='bold', color=C_TEXT_WHITE, ha='center', va='center', fontfamily='sans-serif')
    ax.text(9, 9.1, "EfficientNet-B4 Backbone + Multi-Label Classification Head + Grad-CAM Explainable AI (XAI)", 
            fontsize=11, color=C_TEXT_MUTED, ha='center', va='center', fontfamily='sans-serif')

    def draw_box(x, y, w, h, title, subtitle="", items=[], bg_color=C_BG_CARD, border_color=C_CARD_BORDER, title_color=C_ACCENT_CYAN, radius=0.25):
        # Card Background
        box = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad={radius}", 
                             fc=bg_color, ec=border_color, lw=1.8, zorder=2)
        ax.add_patch(box)
        
        # Header text
        ax.text(x + w/2, y + h - 0.35, title, fontsize=11, fontweight='bold', 
                color=title_color, ha='center', va='center', zorder=3, fontfamily='sans-serif')
        
        if subtitle:
            ax.text(x + w/2, y + h - 0.65, subtitle, fontsize=8.5, fontstyle='italic', 
                    color=C_TEXT_DIM, ha='center', va='center', zorder=3, fontfamily='sans-serif')
            start_y = y + h - 1.0
        else:
            start_y = y + h - 0.75
            
        # Items list
        for i, item in enumerate(items):
            cur_y = start_y - (i * 0.32)
            if cur_y > y + 0.15:
                ax.text(x + 0.25, cur_y, item, fontsize=8.5, color=C_TEXT_WHITE, 
                        ha='left', va='center', zorder=3, fontfamily='sans-serif')

    def draw_arrow(x1, y1, x2, y2, color=C_ACCENT_CYAN, label=""):
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="->", color=color, lw=2.2, shrinkA=4, shrinkB=4),
                    zorder=4)
        if label:
            ax.text((x1+x2)/2, (y1+y2)/2 + 0.18, label, fontsize=8, color=C_TEXT_MUTED, 
                    ha='center', va='center', zorder=5, fontfamily='sans-serif',
                    bbox=dict(boxstyle="round,pad=0.15", fc='#0B132B', ec='none', alpha=0.85))

    # --- 1. Input Stage ---
    draw_box(0.5, 4.8, 2.5, 3.4, "INPUT STAGE", "Frontal Chest X-Ray", [
        "• Modality: DICOM / PNG / JPG",
        "• Resolution: 224 x 224 x 3",
        "• Channels: RGB Format",
        "• Normalization: ImageNet",
        "  μ = [0.485, 0.456, 0.406]",
        "  σ = [0.229, 0.224, 0.225]",
        "• Augmentation: CLAHE, Affine"
    ], title_color=C_TEXT_MUTED)

    # --- 2. Backbone Feature Extractor ---
    draw_box(3.6, 4.2, 3.6, 4.0, "BACKBONE (timm)", "EfficientNet-B4 / DenseNet-121", [
        "• Pretrained on ImageNet-1k",
        "• MBConv (Mobile Inverted Bottleneck)",
        "• Depthwise Separable Conv",
        "• Squeeze-and-Excitation (SE) Attention",
        "• Compound Scaling (Depth/Width/Res)",
        "• Feature Map Extraction:",
        "  conv_head: (B, 1792, 7, 7)",
        "• Global Average Pooling:",
        "  Output: (B, 1792) Feature Vector"
    ], title_color=C_ACCENT_TEAL, border_color=C_ACCENT_TEAL)

    # --- 3. Custom Multi-Label Classification Head ---
    draw_box(7.8, 4.2, 3.4, 4.0, "CLASSIFICATION HEAD", "Multi-Label Dense MLP", [
        "1. Dropout (p = 0.30)",
        "2. Linear Layer (1792 → 512)",
        "3. Batch Normalization / ReLU",
        "4. Dropout (p = 0.15)",
        "5. Linear Output Layer (512 → 6)",
        "6. Independent Sigmoid Activations:",
        "   σ(z_i) = 1 / (1 + e^(-z_i))",
        "   Allows multi-disease co-occurrence",
        "   (No Softmax constraint)"
    ], title_color=C_ACCENT_CYAN, border_color=C_ACCENT_CYAN)

    # --- 4. Output / Prediction Stage ---
    draw_box(11.8, 4.4, 3.0, 3.8, "MULTI-DISEASE OUTPUT", "6 Thoracic Pathologies", [
        "1. Atelectasis [0.0 - 1.0]",
        "2. Cardiomegaly [0.0 - 1.0]",
        "3. Effusion [0.0 - 1.0]",
        "4. Infiltration [0.0 - 1.0]",
        "5. Mass / Lesion [0.0 - 1.0]",
        "6. Pneumonia [0.0 - 1.0]",
        "------------------------------",
        "Threshold: τ = 0.50 (Tunable)",
        "Clinical Risk Classification"
    ], title_color=C_ACCENT_ORANGE, border_color=C_ACCENT_ORANGE)

    # --- 5. Explainable AI (Grad-CAM) Branch ---
    draw_box(5.0, 0.7, 6.2, 2.7, "EXPLAINABLE AI (Grad-CAM Engine)", "Visual Saliency Localization", [
        "• Gradient Computation: α_k^c = (1/Z) ∑_i ∑_j (∂y^c / ∂A_i,j^k)",
        "• Spatial Combination: L_GradCAM^c = ReLU( ∑_k α_k^c A^k )",
        "• Target Layer: backbone.conv_head (Last convolutional feature map)",
        "• Post-Processing: Bilinear Interpolation (7x7 → 224x224) + JET Colormap",
        "• Output: Color heatmap overlaid on original X-ray (α = 0.45)"
    ], title_color=C_ACCENT_PURPLE, border_color=C_ACCENT_PURPLE)

    # --- 6. Grad-CAM Output Preview Box ---
    draw_box(11.8, 0.7, 3.0, 2.7, "XAI HEATMAP OUTPUT", "Visual Explanations", [
        "• Pathology Saliency Maps",
        "• Bounding Focus on Infiltration",
        "• Cardiac Silhouette Isolation",
        "• Pleural Base Localization",
        "• Base64 Web Streaming"
    ], title_color=C_ACCENT_PURPLE, border_color=C_ACCENT_PURPLE)

    # --- 7. Training & Optimization Panel (Bottom Left) ---
    draw_box(0.5, 0.7, 3.9, 2.7, "TRAINING & LOSS DYNAMICS", "Imbalance & Optimization", [
        "• Loss: Focal Loss (α=0.25, γ=2.0)",
        "  FL(p_t) = -α (1 - p_t)^γ log(p_t)",
        "• Positive Weights: pos_weight for skew",
        "• Optimizer: AdamW (lr=1e-4, wd=1e-4)",
        "• Scheduler: CosineAnnealingLR",
        "• Gradient Clipping: norm = 1.0"
    ], title_color=C_ACCENT_RED, border_color=C_ACCENT_RED)

    # --- Connective Flow Arrows ---
    draw_arrow(3.0, 6.5, 3.6, 6.5, label="224x224x3")
    draw_arrow(7.2, 6.2, 7.8, 6.2, label="1792-d")
    draw_arrow(11.2, 6.3, 11.8, 6.3, label="6 Logits")

    # Grad-CAM connections
    # Down from Backbone to Grad-CAM
    ax.annotate("", xy=(6.5, 3.4), xytext=(5.4, 4.2),
                arrowprops=dict(arrowstyle="->", color=C_ACCENT_PURPLE, lw=2.0, linestyle="--"),
                zorder=4)
    ax.text(5.5, 3.7, "Activations A^k", fontsize=7.5, color=C_ACCENT_PURPLE, fontfamily='sans-serif')

    # Backprop gradient from Head to Grad-CAM
    ax.annotate("", xy=(9.5, 3.4), xytext=(9.5, 4.2),
                arrowprops=dict(arrowstyle="->", color=C_ACCENT_PURPLE, lw=2.0, linestyle="--"),
                zorder=4)
    ax.text(9.6, 3.7, "Gradients ∂y^c/∂A^k", fontsize=7.5, color=C_ACCENT_PURPLE, fontfamily='sans-serif')

    # Grad-CAM to Heatmap output
    draw_arrow(11.2, 2.05, 11.8, 2.05, color=C_ACCENT_PURPLE, label="Heatmap")

    # Save outputs
    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='#0B132B')
    
    # Also save to static folder for web app access
    static_path = "static/model_architecture.png"
    os.makedirs(os.path.dirname(static_path), exist_ok=True)
    plt.savefig(static_path, dpi=300, bbox_inches='tight', facecolor='#0B132B')
    
    plt.close()
    print(f"[+] Successfully generated architecture diagram: {output_path} and {static_path}")

if __name__ == "__main__":
    create_architecture_diagram()
