from fastapi import FastAPI
from app.ml_api import router as ml_router
from app.routes.financial_health import router as financial_health_router
from app.routes.explainable_ai import router as explainable_ai_router
from app.routes.what_if import router as what_if_router
from app.routes.counterfactual import router as counterfactual_router
from app.routes.portfolio_risk import router as portfolio_risk_router
from app.routes.fraud_risk import router as fraud_risk_router
from app.routes.model_monitoring import router as model_monitoring_router
from app.routes.token import router as token_router

from app.routes.auth import router as auth_router
from .database import Base, engine
from . import models
from .routes.customer import router as customer_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Banking Credit Risk AI API",
    description="AI-powered Banking Credit Risk Intelligence System",
    version="1.0.0"
)

app.include_router(ml_router)
app.include_router(financial_health_router)
app.include_router(explainable_ai_router)
app.include_router(what_if_router)
app.include_router(counterfactual_router)
app.include_router(
    portfolio_risk_router,
    prefix="/api"
)
app.include_router(
    fraud_risk_router,
    prefix="/api"
)

app.include_router(
    model_monitoring_router,
    prefix="/api"
)
app.include_router(auth_router)



@app.get("/")
def root():

    return {
        "message": "Banking Credit Risk AI API is running"
    }


@app.get("/health")
def health():

    return {
        "status": "healthy"
    }


app.include_router(customer_router)
app.include_router(token_router)