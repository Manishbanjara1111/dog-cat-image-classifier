
from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from tensorflow.keras.models import load_model
from PIL import Image
import numpy as np
import io

# Initialize FastAPI
app = FastAPI(title="Dog and Cat Classifier")

# Allow frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load trained model
model = load_model("model/best_dog_cat_classifier.keras")

# Home endpoint
@app.get("/")
def home():
    return {"message": "Dog and Cat Classifier API is running!"}


# Prediction endpoint
@app.post("/predict")
async def predict(file: UploadFile = File(...)):

    # Read uploaded image
    image_bytes = await file.read()
    image = Image.open(io.BytesIO(image_bytes)).convert("RGB")

    # Resize image
    image = image.resize((128, 128))

    # Convert image to NumPy array
    image_array = np.array(image, dtype=np.float32)

    # Add batch dimension
    image_array = np.expand_dims(image_array, axis=0)

    # Model prediction
    prediction = model.predict(image_array, verbose=0)[0][0]

    # Interpret result
    if prediction >= 0.5:
        label = "Dog"
        confidence = float(prediction)
    else:
        label = "Cat"
        confidence = float(1 - prediction)

    return {
        "prediction": label,
        "confidence": round(confidence * 100, 2)
    }
