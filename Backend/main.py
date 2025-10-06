from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import requests, shutil, base64

app = FastAPI()

# Allow React connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Your Roboflow model URL (replace with your own)
ROBOFLOW_URL = "https://universe.roboflow.com/ds/mIsne5E5dD?key=zYYA4cLk2J"

@app.get("/")
def home():
    return {"message": "Automatic Traffic Sign Detection Online ✅"}

@app.post("/detect")
async def detect(file: UploadFile = File(...)):
    # Save temporary image
    with open("temp.jpg", "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Send to Roboflow API
    with open("temp.jpg", "rb") as f:
        response = requests.post(ROBOFLOW_URL, files={"file": f})

    if response.status_code != 200:
        return {"error": "Detection failed", "status": response.status_code}

    data = response.json()

    # Interpret results
    detections = []
    for pred in data.get("predictions", []):
        detections.append({
            "class": pred["class"],
            "confidence": round(pred["confidence"] * 100, 2)
        })

    return {"detections": detections}
