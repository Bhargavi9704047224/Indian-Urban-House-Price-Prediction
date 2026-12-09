
import os
import joblib
import numpy as np
import pandas as pd

from pathlib import Path
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv
from google import genai

# =====================================================
# LOAD ENVIRONMENT VARIABLES
# =====================================================

BASE_DIR = Path(__file__).resolve().parent

# Load local .env when available.
# On Vercel, environment variables come from project settings.
load_dotenv(BASE_DIR / ".env")

GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")
GEMINI_MODEL = os.environ.get(
    "GEMINI_MODEL",
    "gemini-3.1-flash-lite-preview"
)

client = None

if GEMINI_API_KEY:
    try:
        client = genai.Client(api_key=GEMINI_API_KEY)
        print("Gemini API configured successfully.")
    except Exception as e:
        print("Gemini initialization error:", str(e))
else:
    print("WARNING: GEMINI_API_KEY is not configured.")

# =====================================================
# LOAD MACHINE LEARNING MODEL
# =====================================================

MODEL_PATH = BASE_DIR / "pickle.pkl"

try:
    model = joblib.load(MODEL_PATH)
    print("ML model loaded successfully.")
except Exception as e:
    model = None
    print("ML model loading error:", str(e))

# =====================================================
# FASTAPI APPLICATION
# =====================================================

app = FastAPI(
    title="AI-Based House Price Prediction API",
    description="House Price Prediction using ML and Gemini AI Insights",
    version="2.1"
)

# =====================================================
# PROPERTY INPUT SCHEMA
# =====================================================

class PropertyInput(BaseModel):
    Property_ID: str
    City: str
    Locality_Type: str
    Distance_to_Metro_km: float
    Distance_to_City_Center_km: float
    Property_Type: str
    BHK: int
    Bathrooms: int
    Super_Area_SqFt: float
    Carpet_Area_SqFt: float
    Floor_Number: int
    Total_Floors: int
    Age_of_Property: int
    Furnishing_Status: str
    Parking: int
    Lift_Available: int
    Gated_Community: int
    Balcony_Count: int
    Water_Supply: str
    Power_Backup: str
    Security: int
    Gym_Available: int
    Swimming_Pool: int
    Clubhouse: int
    Children_Play_Area: int
    Park_Nearby: int
    Hospital_Distance_km: float
    School_Distance_km: float
    Shopping_Mall_Distance_km: float
    Road_Width_ft: int
    Facing: str
    Ownership_Type: str
    Construction_Status: str
    Transaction_Type: str
    Nearby_Metro: int
    Near_Main_Road: int
    Air_Quality_Index: int
    Noise_Level_dB: float
    Green_Cover_Percent: float
    Property_Tax_Annual_INR: int
    Maintenance_Monthly_INR: int
    Price_Per_SqFt_INR: float


# =====================================================
# HOUSE PRICE PREDICTION
# =====================================================

@app.post("/predict")
def predict(data: PropertyInput):

    try:
        if model is None:
            raise HTTPException(
                status_code=503,
                detail="ML model is not available."
            )

        df = pd.DataFrame([data.model_dump()])

        property_id = data.Property_ID

        # Remove Property_ID before prediction
        df = df.drop(columns=["Property_ID"])

        # ML prediction
        pred = model.predict(df)[0]

        # Convert log prediction to original price
        price = np.expm1(pred)

        return {
            "Property_ID": property_id,
            "predicted_price_in_lakhs": round(float(price), 2),
            "predicted_price_in_INR": round(
                float(price * 100000), 2
            )
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Prediction error: {str(e)}"
        )


# =====================================================
# GEMINI AI INSIGHTS INPUT
# =====================================================

class AIInsightInput(BaseModel):
    property_details: dict
    predicted_price_in_lakhs: float


# =====================================================
# GEMINI AI PROPERTY ANALYSIS
# =====================================================

@app.post("/ai-insights")
def generate_ai_insights(data: AIInsightInput):

    if client is None:
        raise HTTPException(
            status_code=503,
            detail=(
                "Gemini API key is not configured. "
                "Add GEMINI_API_KEY in Vercel Environment Variables."
            )
        )

    prompt = f"""
You are an Indian real estate property analyst.

Analyze the following property details and ML-predicted price.

PROPERTY DETAILS:
{data.property_details}

ML PREDICTED PRICE:
₹{data.predicted_price_in_lakhs} Lakhs

Provide the following analysis:

1. Price explanation.
2. Important property features affecting its value.
3. Property advantages.
4. Possible disadvantages.
5. Suggestions for buyers.
6. Overall property assessment.

Instructions:
- Use simple English.
- Do not change the ML-predicted price.
- Do not invent current market prices or statistics.
- Base your analysis only on the provided property details.
- Mention that this is AI-generated guidance,
  not a professional property valuation.
"""

    try:
        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt
        )

        return {
            "predicted_price_in_lakhs": data.predicted_price_in_lakhs,
            "ai_insights": response.text
        }

    except Exception as e:
        raise HTTPException(
            status_code=502,
            detail=f"Gemini API error: {str(e)}"
        )


# =====================================================
# HOME / HEALTH CHECK
# =====================================================

@app.get("/")
def home():

    return {
        "message": "House Price Prediction API is running",
        "ml_model_loaded": model is not None,
        "gemini_api_configured": client is not None,
        "gemini_model": GEMINI_MODEL,
        "ml_prediction": "/predict",
        "gemini_ai_insights": "/ai-insights",
        "documentation": "/docs"
    }
