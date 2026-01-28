from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import datetime, timedelta
from typing import Dict
from app.database import get_db
from app.models.user import User
from app.models.customer import Customer, CustomerStatus
from app.models.lead import Lead, LeadStatus
from app.models.pipeline import PipelineDeal, PipelineStage
from app.models.task import Task
from app.utils import get_current_active_user

router = APIRouter()

@router.get("/dashboard")
def get_dashboard_stats(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get comprehensive dashboard statistics"""
    
    # Total customers
    total_customers = db.query(func.count(Customer.id)).scalar() or 0
    active_customers = db.query(func.count(Customer.id)).filter(
        Customer.status == CustomerStatus.ACTIVE
    ).scalar() or 0
    
    # Total leads
    total_leads = db.query(func.count(Lead.id)).scalar()
    converted_leads = db.query(func.count(Lead.id)).filter(
        Lead.status == LeadStatus.CONVERTED
    ).scalar()
    conversion_rate = (converted_leads / total_leads * 100) if total_leads > 0 else 0
    
    # Pipeline revenue
    pipeline_deals = db.query(PipelineDeal).all()
    total_expected_revenue = sum(deal.expected_revenue * (deal.probability / 100) for deal in pipeline_deals)
    closed_revenue = sum(
        deal.expected_revenue for deal in pipeline_deals 
        if deal.stage == PipelineStage.CLOSED
    )
    
    # Monthly revenue (last 30 days)
    thirty_days_ago = datetime.utcnow() - timedelta(days=30)
    monthly_revenue = sum(
        deal.expected_revenue for deal in pipeline_deals
        if deal.closed_at and deal.closed_at >= thirty_days_ago
    )
    
    # Lead sources
    lead_sources = db.query(
        Lead.source,
        func.count(Lead.id).label('count')
    ).group_by(Lead.source).all()
    source_performance = {source.value: count for source, count in lead_sources}
    
    # Pipeline stages
    stage_counts = db.query(
        PipelineDeal.stage,
        func.count(PipelineDeal.id).label('count')
    ).group_by(PipelineDeal.stage).all()
    pipeline_stages = {stage.value: count for stage, count in stage_counts}
    
    # Tasks
    total_tasks = db.query(func.count(Task.id)).scalar() or 0
    completed_tasks = db.query(func.count(Task.id)).filter(
        Task.is_completed == True
    ).scalar() or 0
    
    # AI insights
    high_risk_customers = db.query(func.count(Customer.id)).filter(
        Customer.churn_risk_score > 70
    ).scalar() or 0
    
    high_score_leads = db.query(func.count(Lead.id)).filter(
        Lead.ai_score > 75
    ).scalar() or 0
    
    return {
        "customers": {
            "total": total_customers,
            "active": active_customers,
            "inactive": total_customers - active_customers
        },
        "leads": {
            "total": total_leads,
            "converted": converted_leads,
            "conversion_rate": round(conversion_rate, 2)
        },
        "revenue": {
            "total_expected": round(total_expected_revenue, 2),
            "closed": round(closed_revenue, 2),
            "monthly": round(monthly_revenue, 2)
        },
        "lead_sources": source_performance,
        "pipeline_stages": pipeline_stages,
        "tasks": {
            "total": total_tasks,
            "completed": completed_tasks,
            "pending": total_tasks - completed_tasks
        },
        "ai_insights": {
            "high_risk_customers": high_risk_customers,
            "high_score_leads": high_score_leads
        }
    }

@router.get("/revenue-trend")
def get_revenue_trend(
    days: int = 30,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get revenue trend over time"""
    end_date = datetime.utcnow()
    start_date = end_date - timedelta(days=days)
    
    deals = db.query(PipelineDeal).filter(
        PipelineDeal.closed_at >= start_date,
        PipelineDeal.closed_at <= end_date
    ).all()
    
    # Group by date
    revenue_by_date = {}
    for deal in deals:
        date_key = deal.closed_at.date().isoformat()
        revenue_by_date[date_key] = revenue_by_date.get(date_key, 0) + deal.expected_revenue
    
    return {
        "period_days": days,
        "revenue_by_date": revenue_by_date,
        "total_revenue": sum(revenue_by_date.values())
    }
