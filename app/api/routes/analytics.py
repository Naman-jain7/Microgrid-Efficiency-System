from fastapi import APIRouter, HTTPException
import os, csv

router = APIRouter()
BASE_DIR = os.getcwd()


@router.get("/chart-data")
def get_chart_data():
    csv_file_path = os.path.join(BASE_DIR, "ml", "time_series", "dataset.csv")

    START_ROW, END_ROW = 33, 43
    labels, load_data, solar_data = [], [], []

    try:
        with open(csv_file_path, "r") as file:
            reader = csv.reader(file)

            for i, row in enumerate(reader):
                if START_ROW <= i <= END_ROW and len(row) >= 3:
                    labels.append(row[0].split(" ")[1])
                    load_data.append(float(row[1]))
                    solar_data.append(float(row[2]))

        return {"labels": labels, "load": load_data, "solar": solar_data}

    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="CSV not found")
