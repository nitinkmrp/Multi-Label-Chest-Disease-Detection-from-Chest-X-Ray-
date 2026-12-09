import os
import json
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader, Subset
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score, precision_recall_fscore_support, hamming_loss

from src.config import DISEASE_CLASSES, LEARNING_RATE, BATCH_SIZE, EPOCHS, MODEL_PATH, METRICS_PATH
from src.model import get_model
from src.dataset import ChestXrayDataset, calculate_pos_weights


# ── Focal Loss ───────────────────────────────────────────────────────────────

class FocalLoss(nn.Module):
    """
    Focal Loss for multi-label classification.
    Focuses training on hard, misclassified examples and down-weights easy ones.
    Significantly improves performance on rare disease classes (Pneumonia, Mass).

    Formula: FL(p_t) = -alpha * (1 - p_t)^gamma * log(p_t)

    Args:
        alpha: Weighting factor for positive class (0.25 recommended)
        gamma: Focusing parameter — higher = more focus on hard examples (2.0 recommended)
        pos_weight: Per-class imbalance weights (same as BCEWithLogitsLoss)
    """
    def __init__(self, alpha=0.25, gamma=2.0, pos_weight=None):
        super().__init__()
        self.alpha = alpha
        self.gamma = gamma
        self.pos_weight = pos_weight

    def forward(self, logits, targets):
        bce = nn.functional.binary_cross_entropy_with_logits(
            logits, targets,
            pos_weight=self.pos_weight,
            reduction='none'
        )
        # p_t: probability of correct class
        probs = torch.sigmoid(logits)
        p_t = probs * targets + (1 - probs) * (1 - targets)
        focal_weight = self.alpha * (1 - p_t) ** self.gamma
        focal_loss = focal_weight * bce
        return focal_loss.mean()


# ── Training Pipeline ────────────────────────────────────────────────────────

def train_and_evaluate(num_samples=300, epochs=EPOCHS, lr=LEARNING_RATE):
    """
    Upgraded end-to-end multi-label training pipeline.

    Improvements over v1:
      ✅ Proper stratified train / val / test split (no data leakage)
      ✅ EfficientNet-B4 backbone via timm (higher accuracy)
      ✅ Focal Loss (better handling of rare disease classes)
      ✅ CosineAnnealingLR scheduler (better convergence)
      ✅ Albumentations augmentation for training set
      ✅ Best checkpoint saved on validation AUROC (not F1)
      ✅ Early stopping on plateau (patience=5)
    """
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"[+] Initializing Upgraded Training Pipeline on: {device}")
    print(f"    Epochs: {epochs} | LR: {lr} | Batch: {BATCH_SIZE} | Samples: {num_samples}")

    # ── Step 1: Build full dataset (labels only, no transform yet) ──────────
    full_dataset_raw = ChestXrayDataset(num_samples=num_samples, augment=False)
    all_indices = list(range(len(full_dataset_raw)))

    # Collect all labels for stratified split
    all_labels = np.array([full_dataset_raw.samples[i]["labels"] for i in all_indices])

    # ── Step 2: Stratified split — 70% train | 15% val | 15% test ───────────
    # Use first disease column as stratification proxy
    stratify_col = all_labels[:, 0].astype(int)

    train_idx, temp_idx = train_test_split(
        all_indices,
        test_size=0.30,
        random_state=42,
        stratify=stratify_col
    )
    val_idx, test_idx = train_test_split(
        temp_idx,
        test_size=0.50,
        random_state=42,
        stratify=stratify_col[temp_idx]
    )
    print(f"[+] Split: Train={len(train_idx)} | Val={len(val_idx)} | Test={len(test_idx)}")

    # ── Step 3: Create split-specific datasets with correct transforms ───────
    train_dataset = ChestXrayDataset(
        samples=[full_dataset_raw.samples[i] for i in train_idx],
        augment=True    # training augmentations ON
    )
    val_dataset = ChestXrayDataset(
        samples=[full_dataset_raw.samples[i] for i in val_idx],
        augment=False   # no augmentation for validation
    )
    test_dataset = ChestXrayDataset(
        samples=[full_dataset_raw.samples[i] for i in test_idx],
        augment=False   # no augmentation for final test
    )

    train_loader = DataLoader(train_dataset, batch_size=BATCH_SIZE, shuffle=True,
                              num_workers=0, pin_memory=device.type == 'cuda')
    val_loader   = DataLoader(val_dataset,   batch_size=BATCH_SIZE, shuffle=False, num_workers=0)
    test_loader  = DataLoader(test_dataset,  batch_size=BATCH_SIZE, shuffle=False, num_workers=0)

    # ── Step 4: Compute class weights from TRAINING SET ONLY ────────────────
    train_labels = [full_dataset_raw.samples[i]["labels"] for i in train_idx]
    pos_weights = calculate_pos_weights(train_labels).to(device)
    print(f"[+] Class imbalance weights: {[round(w, 2) for w in pos_weights.tolist()]}")

    # ── Step 5: Model, Loss, Optimizer, Scheduler ───────────────────────────
    model = get_model(num_classes=len(DISEASE_CLASSES), pretrained=True).to(device)

    # Focal Loss with class-imbalance pos_weights
    criterion = FocalLoss(alpha=0.25, gamma=2.0, pos_weight=pos_weights)
    print("[+] Using Focal Loss (alpha=0.25, gamma=2.0) — better for rare disease classes")

    optimizer = optim.AdamW(model.parameters(), lr=lr, weight_decay=1e-4)

    # CosineAnnealingLR — smoothly reduces LR over all epochs
    scheduler = optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=epochs, eta_min=1e-6)
    print(f"[+] Using CosineAnnealingLR scheduler (T_max={epochs})")

    # ── Step 6: Training Loop ───────────────────────────────────────────────
    best_auroc = 0.0
    best_metrics = {}
    patience_counter = 0
    PATIENCE = 5  # early stopping

    for epoch in range(1, epochs + 1):
        model.train()
        running_loss = 0.0

        for images, targets in train_loader:
            images, targets = images.to(device), targets.to(device)
            optimizer.zero_grad()
            logits = model(images)
            loss = criterion(logits, targets)
            loss.backward()
            # Gradient clipping — prevents exploding gradients
            nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)
            optimizer.step()
            running_loss += loss.item() * images.size(0)

        epoch_loss = running_loss / len(train_dataset)
        current_lr = scheduler.get_last_lr()[0]
        scheduler.step()

        # Evaluate on validation set (NOT test set)
        val_metrics = evaluate_model(model, val_loader, device)
        print(
            f"Epoch [{epoch:02d}/{epochs}] "
            f"Loss: {epoch_loss:.4f} | "
            f"Val AUROC: {val_metrics['mean_auroc']:.4f} | "
            f"Val F1: {val_metrics['macro_f1']:.4f} | "
            f"LR: {current_lr:.2e}"
        )

        # Save best checkpoint based on validation AUROC
        if val_metrics['mean_auroc'] > best_auroc:
            best_auroc = val_metrics['mean_auroc']
            best_metrics = val_metrics
            patience_counter = 0
            torch.save(model.state_dict(), MODEL_PATH)
            print(f"  --> ✅ New best! Val AUROC={best_auroc:.4f} — checkpoint saved.")
        else:
            patience_counter += 1
            if patience_counter >= PATIENCE:
                print(f"  --> ⏹ Early stopping triggered at epoch {epoch} (no improvement for {PATIENCE} epochs)")
                break

    # ── Step 7: Final Evaluation on held-out TEST SET ───────────────────────
    print("\n[+] Loading best checkpoint for final test evaluation...")
    model.load_state_dict(torch.load(MODEL_PATH, map_location=device))
    test_metrics = evaluate_model(model, test_loader, device)

    print("\n" + "="*60)
    print("  FINAL TEST SET RESULTS (held-out, never seen during training)")
    print("="*60)
    print(f"  Mean AUROC    : {test_metrics['mean_auroc']:.4f}")
    print(f"  Macro F1      : {test_metrics['macro_f1']:.4f}")
    print(f"  Macro Precision: {test_metrics['macro_precision']:.4f}")
    print(f"  Macro Recall  : {test_metrics['macro_recall']:.4f}")
    print(f"  Hamming Loss  : {test_metrics['hamming_loss']:.4f}")
    print("="*60)

    # Save test metrics to artifact
    with open(METRICS_PATH, "w") as f:
        json.dump(test_metrics, f, indent=4)
    print(f"[+] Test metrics saved to {METRICS_PATH}")
    return test_metrics


# ── Evaluation Helper ────────────────────────────────────────────────────────

def evaluate_model(model, loader, device=None, threshold=0.5):
    """
    Calculates per-class and global evaluation metrics on any DataLoader.
    Metrics: AUROC, Precision, Recall, F1, Hamming Loss.
    """
    if device is None:
        device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

    model.eval()
    all_preds, all_targets = [], []

    with torch.no_grad():
        for images, targets in loader:
            images = images.to(device)
            logits = model(images)
            probs = torch.sigmoid(logits).cpu().numpy()
            all_preds.append(probs)
            all_targets.append(targets.numpy())

    y_probs = np.vstack(all_preds)
    y_true  = np.vstack(all_targets)
    y_pred  = (y_probs >= threshold).astype(int)

    # Per-class AUROC
    per_class_auroc = {}
    auroc_list = []
    for i, disease in enumerate(DISEASE_CLASSES):
        try:
            # roc_auc_score needs both classes present
            if len(np.unique(y_true[:, i])) < 2:
                auc = 0.5   # uninformative — single class in split
            else:
                auc = roc_auc_score(y_true[:, i], y_probs[:, i])
        except Exception:
            auc = 0.5
        per_class_auroc[disease] = round(float(auc), 4)
        auroc_list.append(auc)

    mean_auroc = round(float(np.mean(auroc_list)), 4)

    # Macro-averaged classification metrics
    precision, recall, f1, _ = precision_recall_fscore_support(
        y_true, y_pred, average=None, zero_division=0)
    macro_p, macro_r, macro_f1, _ = precision_recall_fscore_support(
        y_true, y_pred, average='macro', zero_division=0)

    per_class_metrics = {}
    for i, disease in enumerate(DISEASE_CLASSES):
        per_class_metrics[disease] = {
            "auroc":     per_class_auroc[disease],
            "precision": round(float(precision[i]), 4),
            "recall":    round(float(recall[i]), 4),
            "f1_score":  round(float(f1[i]), 4)
        }

    h_loss = round(float(hamming_loss(y_true, y_pred)), 4)

    return {
        "mean_auroc":       mean_auroc,
        "macro_precision":  round(float(macro_p), 4),
        "macro_recall":     round(float(macro_r), 4),
        "macro_f1":         round(float(macro_f1), 4),
        "hamming_loss":     h_loss,
        "per_class":        per_class_metrics
    }
