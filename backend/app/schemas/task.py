from pydantic import BaseModel, field_validator
from datetime import datetime, date
from typing import Optional, Union
from app.models.task import TaskPriority, TaskStatus

class TaskBase(BaseModel):
    title: str
    description: Optional[str] = None
    priority: TaskPriority
    status: TaskStatus
    due_date: Optional[datetime] = None

class TaskCreate(TaskBase):
    customer_id: Optional[int] = None
    assigned_to_id: Optional[int] = None  # Made optional, will default to current user
    
    @field_validator('due_date', mode='before')
    @classmethod
    def parse_due_date(cls, v):
        if v is None:
            return v
        if isinstance(v, datetime):
            return v
        if isinstance(v, date):
            return datetime.combine(v, datetime.min.time())
        if isinstance(v, str):
            try:
                if len(v) == 10 and '-' in v:
                    return datetime.strptime(v, '%Y-%m-%d')
                elif 'T' in v:
                    return datetime.fromisoformat(v.replace('Z', '+00:00'))
                else:
                    for fmt in ['%Y-%m-%d %H:%M:%S', '%Y-%m-%d %H:%M', '%m/%d/%Y']:
                        try:
                            return datetime.strptime(v, fmt)
                        except ValueError:
                            continue
                    raise ValueError(f"Unable to parse date: {v}")
            except ValueError:
                raise ValueError(f"Invalid date format: {v}. Expected YYYY-MM-DD or ISO datetime format.")
        return v
    
    @field_validator('priority', mode='before')
    @classmethod
    def parse_priority(cls, v):
        if v is None:
            return v
        if isinstance(v, str):
            priority_map = {
                'Low': 'low', 'Medium': 'medium', 'High': 'high', 'Urgent': 'urgent'
            }
            return priority_map.get(v, v.lower())
        return v
    
    @field_validator('status', mode='before')
    @classmethod
    def parse_status(cls, v):
        if v is None:
            return v
        if isinstance(v, str):
            status_map = {
                'Pending': 'pending', 'In Progress': 'in_progress', 
                'Completed': 'completed', 'Cancelled': 'cancelled'
            }
            return status_map.get(v, v.lower().replace(' ', '_'))
        return v

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    priority: Optional[TaskPriority] = None
    status: Optional[TaskStatus] = None
    due_date: Optional[Union[datetime, date, str]] = None
    is_completed: Optional[bool] = None
    assigned_to_id: Optional[int] = None
    
    @field_validator('priority', mode='before')
    @classmethod
    def parse_priority(cls, v):
        if v is None:
            return v
        if isinstance(v, str):
            # Convert frontend format to backend enum format
            priority_map = {
                'Low': 'low',
                'Medium': 'medium', 
                'High': 'high',
                'Urgent': 'urgent'
            }
            return priority_map.get(v, v.lower())
        return v
    
    @field_validator('status', mode='before')
    @classmethod
    def parse_status(cls, v):
        if v is None:
            return v
        if isinstance(v, str):
            # Convert frontend format to backend enum format
            status_map = {
                'Pending': 'pending',
                'In Progress': 'in_progress',
                'Completed': 'completed',
                'Cancelled': 'cancelled'
            }
            return status_map.get(v, v.lower().replace(' ', '_'))
        return v

class TaskResponse(TaskBase):
    id: int
    is_completed: bool
    customer_id: Optional[int]
    assigned_to_id: int  # Required field as per model
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True
