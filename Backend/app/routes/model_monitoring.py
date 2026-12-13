from fastapi import APIRouter
from pydantic import BaseModel
from typing import List

router = APIRouter()


class PredictionRecord(BaseModel):
    risk_level: str


class MonitoringInput(BaseModel):
    predictions: List[PredictionRecord]


@router.post("/model-monitoring")
def model_monitoring(data: MonitoringInput):

    total_predictions = len(data.predictions)

    if total_predictions == 0:
        return {
            "error": "No prediction data provided"
        }

    # -----------------------------------------
    # Risk distribution
    # -----------------------------------------

    low_count = 0
    medium_count = 0
    high_count = 0

    for prediction in data.predictions:

        risk = prediction.risk_level.upper()

        if risk == "LOW":
            low_count += 1

        elif risk == "MEDIUM":
            medium_count += 1

        elif risk == "HIGH":
            high_count += 1

    # -----------------------------------------
    # Percentages
    # -----------------------------------------

    low_percentage = round(
        (low_count / total_predictions) * 100,
        2
    )

    medium_percentage = round(
        (medium_count / total_predictions) * 100,
        2
    )

    high_percentage = round(
        (high_count / total_predictions) * 100,
        2
    )

    # -----------------------------------------
    # Monitoring status
    # -----------------------------------------

    if high_percentage >= 40:

        model_status = "DRIFT"

        message = (
            "High-risk prediction distribution has increased significantly."
        )

    elif high_percentage >= 25:

        model_status = "WARNING"

        message = (
            "High-risk predictions require monitoring."
        )

    else:

        model_status = "STABLE"

        message = (
            "Prediction distribution is within the monitoring threshold."
        )

    return {
        "model_status": model_status,

        "message": message,

        "total_predictions": total_predictions,

        "prediction_distribution": {
            "LOW": low_count,
            "MEDIUM": medium_count,
            "HIGH": high_count
        },

        "prediction_percentages": {
            "LOW": low_percentage,
            "MEDIUM": medium_percentage,
            "HIGH": high_percentage
        }
    }