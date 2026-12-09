import os
import io
import json
import base64
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.requests import Request
from PIL import Image

from src.config import STATIC_DIR, SAMPLE_DIR, ARTIFACTS_DIR, METRICS_PATH, DEFAULT_THRESHOLD, DISEASE_CLASSES
from src.inference import InferenceEngine

app = FastAPI(
    title="Multi-Label Chest Disease Detection System",
    description="DenseNet-121 Multi-Disease Classification & Grad-CAM Explainable AI API",
    version="1.0.0"
)

# Mount Static Files & Templates
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")
templates = Jinja2Templates(directory="templates")

# Initialize Inference Engine
engine = InferenceEngine()

@app.get("/", response_class=HTMLResponse)
async def serve_index(request: Request):
    """Render main web application GUI dashboard."""
    return templates.TemplateResponse(request=request, name="index.html")

@app.post("/api/predict")
async def predict_xray(
    file: UploadFile = File(None),
    sample_name: str = Form(None),
    threshold: float = Form(DEFAULT_THRESHOLD)
):
    """
    Primary multi-disease inference endpoint.
    Accepts raw X-ray image upload or sample selection, returns disease probabilities
    and Grad-CAM visual heatmaps.
    """
    pil_image = None

    if file and file.filename:
        contents = await file.read()
        try:
            pil_image = Image.open(io.BytesIO(contents)).convert("RGB")
        except Exception as e:
            raise HTTPException(status_code=400, detail=f"Invalid image format: {str(e)}")

    elif sample_name:
        sample_path = os.path.join(SAMPLE_DIR, sample_name)
        if os.path.exists(sample_path):
            pil_image = Image.open(sample_path).convert("RGB")
        else:
            raise HTTPException(status_code=404, detail=f"Sample X-ray '{sample_name}' not found.")
    else:
        raise HTTPException(status_code=400, detail="Please provide either an uploaded image or select a sample X-ray.")

    # Run inference engine
    results = engine.predict_image(pil_image, threshold=threshold)
    
    # Add input original image base64 format for preview synchronization
    buffered = io.BytesIO()
    pil_image.save(buffered, format="PNG")
    original_b64 = f"data:image/png;base64,{base64.b64encode(buffered.getvalue()).decode('utf-8')}"
    results["original_image_b64"] = original_b64

    return JSONResponse(content=results)

@app.get("/api/metrics")
async def get_metrics():
    """Retrieve model validation performance metrics (AUROC, F1, Hamming Loss)."""
    if os.path.exists(METRICS_PATH):
        with open(METRICS_PATH, "r") as f:
            metrics = json.load(f)
        return JSONResponse(content=metrics)
    else:
        return JSONResponse(content={"error": "Metrics file not found."}, status_code=444)

@app.get("/api/samples")
async def get_sample_list():
    """List available demo X-ray samples with anatomical descriptions."""
    samples = [
        {
            "id": "sample_normal.jpg",
            "title": "Normal Radiograph",
            "subtitle": "Unremarkable Chest Anatomy",
            "url": "/static/samples/sample_normal.jpg"
        },
        {
            "id": "sample_cardiomegaly_effusion.jpg",
            "title": "Cardiomegaly + Effusion",
            "subtitle": "Enlarged Heart & Fluid Accumulation",
            "url": "/static/samples/sample_cardiomegaly_effusion.jpg"
        },
        {
            "id": "sample_pneumonia_infiltration.jpg",
            "title": "Pneumonia + Infiltration",
            "subtitle": "Infectious Consolidation & Parenchymal Shadows",
            "url": "/static/samples/sample_pneumonia_infiltration.jpg"
        },
        {
            "id": "sample_mass_atelectasis.jpg",
            "title": "Thoracic Mass + Atelectasis",
            "subtitle": "Pulmonary Lesion & Segmental Collapse",
            "url": "/static/samples/sample_mass_atelectasis.jpg"
        }
    ]
    return JSONResponse(content=samples)
