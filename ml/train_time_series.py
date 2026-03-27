import os
import pandas as pd
import numpy as np
import tensorflow as tf
from tensorflow.keras import layers, models
from tensorflow.keras.layers import Conv1D, BatchNormalization, ReLU, Add, Dense, Input, GlobalAveragePooling1D
from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics import mean_squared_error
from tensorflow.keras.callbacks import EarlyStopping, ModelCheckpoint
import mlflow
import mlflow.tensorflow
import dagshub
from dotenv import load_dotenv

load_dotenv()

REPO_OWNER = os.getenv("DAGSHUB_REPO_OWNER")
REPO_NAME = os.getenv("DAGSHUB_REPO_NAME")
DAGSHUB_TOKEN = os.getenv("DAGSHUB_TOKEN")

# Initialize DagsHub for MLflow tracking
dagshub.init(repo_owner=REPO_OWNER, repo_name=REPO_NAME, mlflow=True)

# ---------------------------------------------------------
# DATA PREPARATION (Based on TimeSeriesFinal.ipynb)
# ---------------------------------------------------------
def clean_solar_data(path):
    df = pd.read_csv(path)
    df['Time'] = pd.to_datetime(df['Time'], format='%d-%m-%Y %H:%M')
    df.set_index('Time', inplace=True)
    df = df.sort_index()
    df = df[~df.index.duplicated(keep='first')]
    # Fill missing timestamps (15-min intervals)
    full_idx = pd.date_range(df.index.min(), df.index.max(), freq='15T')
    df = df.reindex(full_idx)
    df['generation(kWh)'] = df['generation(kWh)'].interpolate().fillna(0)
    # Clip extreme outliers
    df['generation(kWh)'] = df['generation(kWh)'].clip(lower=0, upper=df['generation(kWh)'].quantile(0.999))
    return df

def create_window_data(data, window):
    X, y = [], []
    for i in range(len(data) - window):
        X.append(data[i:i+window])
        y.append(data[i+window])
    return np.array(X), np.array(y)

# ---------------------------------------------------------
# MODEL ARCHITECTURE (TCN - Temporal Convolutional Network)
# ---------------------------------------------------------
def TCN_block(x, filters, dilation):
    prev = x
    x = Conv1D(filters, kernel_size=3, padding="causal", dilation_rate=dilation)(x)
    x = BatchNormalization()(x)
    x = ReLU()(x)
    x = Conv1D(filters, kernel_size=3, padding="causal", dilation_rate=dilation)(x)
    x = BatchNormalization()(x)
    if prev.shape[-1] != x.shape[-1]:
        prev = Conv1D(filters, kernel_size=1, padding="same")(prev)
    x = Add()([x, prev])
    x = ReLU()(x)
    return x

def build_tcn(input_shape):
    inputs = Input(shape=input_shape)
    x = TCN_block(inputs, 32, dilation=1)
    x = TCN_block(x, 32, dilation=2)
    x = TCN_block(x, 32, dilation=4)
    x = TCN_block(x, 32, dilation=8)
    x = GlobalAveragePooling1D()(x)
    outputs = Dense(1)(x)
    return models.Model(inputs, outputs)

# ---------------------------------------------------------
# TRAINING & LOGGING
# ---------------------------------------------------------
def train_and_log_ts():
    # Load dataset
    dataset_path = "ml/time_series/dataset.csv"
    if not os.path.exists(dataset_path):
        # Handle file naming variations (e.g. Dataset.csv vs dataset.csv)
        if os.path.exists("ml/time_series/Dataset.csv"):
            dataset_path = "ml/time_series/Dataset.csv"
        else:
            raise FileNotFoundError("Solar dataset not found in ml/time_series/")

    df = clean_solar_data(dataset_path)
    
    # Scaling
    scaler = MinMaxScaler()
    df['gen_scaled'] = scaler.fit_transform(df[['generation(kWh)']])
    values = df['gen_scaled'].values
    
    WINDOW = 96 # 24 hours
    X, y = create_window_data(values, WINDOW)
    X = X.reshape(X.shape[0], X.shape[1], 1)
    
    # Split
    split = int(0.8 * len(X))
    X_train, X_val = X[:split], X[split:]
    y_train, y_val = y[:split], y[split:]
    
    # MLflow tracking
    mlflow.tensorflow.autolog()
    
    with mlflow.start_run(run_name="Power_Demand_Forecasting"):
        model = build_tcn((WINDOW, 1))
        model.compile(optimizer='adam', loss='mse', metrics=['mae'])
        
        callbacks = [
            EarlyStopping(monitor='val_loss', patience=5, restore_best_weights=True),
            ModelCheckpoint("ml/time_series/tcn_best_model.keras", save_best_only=True)
        ]
        
        model.fit(
            X_train, y_train,
            validation_data=(X_val, y_val),
            epochs=25,
            batch_size=32,
            callbacks=callbacks,
            verbose=1
        )
        
        # Log model to DagsHub Artifacts
        mlflow.tensorflow.log_model(
            model,
            artifact_path="model",
            registered_model_name="Microgrid_Forecaster"
        )
        
        # Evaluate
        preds = model.predict(X_val)
        mse = mean_squared_error(y_val, preds)
        mlflow.log_metric("final_mse", mse)
        print(f"Final Validation MSE: {mse}")

if __name__ == "__main__":
    train_and_log_ts()
