import os

# Base Directories
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_DIR = os.path.join(BASE_DIR, "models")
STATIC_DIR = os.path.join(BASE_DIR, "static")
SAMPLE_DIR = os.path.join(STATIC_DIR, "samples")
ARTIFACTS_DIR = os.path.join(BASE_DIR, "artifacts")

os.makedirs(MODEL_DIR, exist_ok=True)
os.makedirs(STATIC_DIR, exist_ok=True)
os.makedirs(SAMPLE_DIR, exist_ok=True)
os.makedirs(ARTIFACTS_DIR, exist_ok=True)

# Target thoracic diseases for multi-label classification
DISEASE_CLASSES = [
    "Atelectasis",
    "Cardiomegaly",
    "Effusion",
    "Infiltration",
    "Mass",
    "Pneumonia"
]

# Extended NIH labels (if extended evaluation is desired)
EXTENDED_DISEASE_CLASSES = [
    "Atelectasis", "Cardiomegaly", "Effusion", "Infiltration", "Mass", "Nodule",
    "Pneumonia", "Pneumothorax", "Consolidation", "Edema", "Emphysema", "Fibrosis",
    "Pleural_Thickening", "Hernia"
]

# Clinical Metadata & Descriptions per Disease
DISEASE_METADATA = {
    "Atelectasis": {
        "full_name": "Pulmonary Atelectasis",
        "description": "Partial or complete collapse of a lung segment, causing reduced oxygen exchange.",
        "urgency": "Moderate",
        "recommendation": "Perform inspiratory spirometry, follow up with arterial blood gas (ABG) analysis."
    },
    "Cardiomegaly": {
        "full_name": "Cardiomegaly (Enlarged Heart)",
        "description": "Enlargement of the heart beyond normal cardiothoracic ratio (>0.5).",
        "urgency": "High",
        "recommendation": "Schedule urgent Echocardiogram (ECG/Echo) and cardiac evaluation."
    },
    "Effusion": {
        "full_name": "Pleural Effusion",
        "description": "Abnormal accumulation of fluid between the layers of the pleura in the chest cavity.",
        "urgency": "High",
        "recommendation": "Assess for thoracentesis if symptomatic; monitor fluid volume."
    },
    "Infiltration": {
        "full_name": "Pulmonary Infiltration",
        "description": "Substance denser than air (pus, fluid, blood, or cells) lingering in lung tissue parenchyma.",
        "urgency": "Moderate",
        "recommendation": "Correlation with inflammatory markers (CRP, WBC) and targeted antibiotic regimen."
    },
    "Mass": {
        "full_name": "Thoracic Mass / Lesion",
        "description": "Localized pulmonary opacity greater than 3 cm in diameter, requiring diagnostic workup.",
        "urgency": "Critical",
        "recommendation": "Recommend contrast-enhanced Chest CT scan and immediate pulmonology consult."
    },
    "Pneumonia": {
        "full_name": "Acute Pneumonia",
        "description": "Infectious inflammation of the lung alveoli, filled with fluid or purulent material.",
        "urgency": "High",
        "recommendation": "Empiric antimicrobial therapy, clinical vitals monitoring, oxygen saturation check."
    }
}

# Model Hyperparameters
IMAGE_SIZE = (224, 224)
BATCH_SIZE = 16
LEARNING_RATE = 1e-4
EPOCHS = 5
DEFAULT_THRESHOLD = 0.50

# Path to trained model weights
MODEL_PATH = os.path.join(MODEL_DIR, "densenet121_multilabel.pth")
METRICS_PATH = os.path.join(ARTIFACTS_DIR, "model_metrics.json")
