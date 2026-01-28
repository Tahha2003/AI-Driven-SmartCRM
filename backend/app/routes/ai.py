from fastapi import APIRouter, Depends
from pydantic import BaseModel
from typing import Optional, Dict
from app.models.user import User
from app.utils import get_current_active_user
from app.services.ai_service import AIService

router = APIRouter()
ai_service = AIService()

class SentimentAnalysisRequest(BaseModel):
    text: str

class ChurnPredictionRequest(BaseModel):
    customer_data: Dict

class SalesContentRequest(BaseModel):
    prompt: str
    context: Optional[Dict] = None

@router.post("/sentiment")
def analyze_sentiment(
    request: SentimentAnalysisRequest,
    current_user: User = Depends(get_current_active_user)
):
    """Analyze sentiment of text"""
    result = ai_service.analyze_sentiment(request.text)
    return result

@router.post("/churn-prediction")
def predict_churn(
    request: ChurnPredictionRequest,
    current_user: User = Depends(get_current_active_user)
):
    """Predict customer churn risk"""
    risk_score = ai_service.predict_churn_risk(request.customer_data)
    return {
        "churn_risk_score": risk_score,
        "risk_level": "high" if risk_score > 70 else "medium" if risk_score > 40 else "low"
    }

@router.post("/sales-assistant")
def generate_sales_content(
    request: SalesContentRequest,
    current_user: User = Depends(get_current_active_user)
):
    """Generate sales content using AI"""
    content = ai_service.generate_sales_content(request.prompt, request.context)
    return {"content": content}

@router.get("/lead-score-features")
def get_lead_score_features(current_user: User = Depends(get_current_active_user)):
    """Get feature importance for lead scoring"""
    return {
        "features": [
            {"name": "Lead Source", "importance": 0.35},
            {"name": "Expected Value", "importance": 0.40},
            {"name": "Company Information", "importance": 0.25}
        ]
    }
