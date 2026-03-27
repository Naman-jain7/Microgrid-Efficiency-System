import os
import csv
import numpy as np
import tensorflow as tf
from fastapi import APIRouter, Request, Depends
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from datetime import datetime, timedelta
from app.core.auth import get_current_user

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")

MODEL_PATH = os.path.join(os.getcwd(), "ml", "time_series", "tcn_model.keras")
CSV_PATH = os.path.join(os.getcwd(), "ml", "time_series", "dataset.csv")
WINDOW = 96
FORECAST_STEPS = 12

model = None


def get_model():
    global model
    if model is None:
        model = tf.keras.models.load_model(MODEL_PATH, compile=False)
    return model


def get_solar_data():
    data = []
    with open(CSV_PATH, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            val = row["generation(kWh)"]
            if val.upper() == "NA":
                data.append(0.0)
            else:
                data.append(float(val))
    return np.array(data)


def get_scaler_params(data):
    return data.min(), data.max()


def inverse_transform(value, min_val, max_val):
    return value * (max_val - min_val) + min_val


@router.get("/predictions", response_class=HTMLResponse)
def predictions(request: Request, user=Depends(get_current_user)):
    return templates.TemplateResponse(
        request=request,
        name="prediction.html",
        context={"request": request, "user": user},
    )


@router.get("/forecast-data")
async def get_forecast():
    try:
        # 1. Setup Data
        full_data = get_solar_data() # Assuming this returns a 1D array/Series of generation(kWh)
        min_val, max_val = get_scaler_params(full_data)

        # 2. Scale and Prepare Initial Window
        input_sequence = full_data[-WINDOW:]
        # Manual scaling (MinMaxScaler logic)
        scaled_input = (input_sequence - min_val) / (max_val - min_val)
        
        # Prepare the rolling buffer in shape (1, WINDOW, 1)
        current_batch = scaled_input.reshape(1, WINDOW, 1).astype(np.float32)
        
        forecasts = []
        model = get_model()

        # 3. Recursive Forecasting Loop
        for _ in range(FORECAST_STEPS):
            # Predict next step
            pred = model.predict(current_batch, verbose=0)[0, 0]
            forecasts.append(pred)
            
            # Create prediction tensor for concatenation
            pred_tensor = np.array([[[pred]]], dtype=np.float32)
            
            # Slide window: drop index 1, append prediction at the end
            current_batch = np.append(current_batch[:, 1:, :], pred_tensor, axis=1)

        # 4. Inverse Transform and Format
        actual_forecasts = [
            float(f * (max_val - min_val) + min_val) for f in forecasts
        ]

        # 5. Generate Time Labels
        now = datetime.now()
        labels = [
            (now + timedelta(minutes=15 * (i + 1))).strftime("%H:%M")
            for i in range(FORECAST_STEPS)
        ]

        return {
            "labels": labels, 
            "forecast": [round(f, 2) for f in actual_forecasts]
        }
    except Exception as e:
        return {"error": str(e)}