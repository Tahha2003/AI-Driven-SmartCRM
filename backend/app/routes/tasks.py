from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from sqlalchemy.orm import Session
from typing import List
import logging
import json
from app.database import get_db
from app.models.user import User
from app.models.task import Task
from app.schemas.task import TaskCreate, TaskUpdate, TaskResponse
from app.utils import get_current_active_user

router = APIRouter()
logger = logging.getLogger(__name__)

@router.post("/debug/raw")
async def debug_raw_request(request: Request):
    """Debug endpoint to see raw request data"""
    try:
        body = await request.body()
        headers = dict(request.headers)
        return {
            "method": request.method,
            "url": str(request.url),
            "headers": headers,
            "body": body.decode() if body else None,
            "content_type": headers.get("content-type")
        }
    except Exception as e:
        return {"error": str(e)}

@router.get("/", response_model=List[TaskResponse])
def get_tasks(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    tasks = db.query(Task).offset(skip).limit(limit).all()
    return tasks

@router.post("/", response_model=TaskResponse)
async def create_task(
    request: Request,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    try:
        # Get raw body for debugging
        body = await request.body()
        logger.info(f"Raw request body: {body.decode()}")
        
        # Parse the request manually to catch validation errors
        try:
            import json
            raw_data = json.loads(body.decode())
            logger.info(f"Parsed JSON data: {raw_data}")
            
            # Validate with Pydantic
            task = TaskCreate(**raw_data)
            logger.info(f"TaskCreate validation successful: {task.dict()}")
            
        except json.JSONDecodeError as e:
            logger.error(f"JSON decode error: {e}")
            raise HTTPException(status_code=400, detail=f"Invalid JSON: {str(e)}")
        except Exception as e:
            logger.error(f"Pydantic validation error: {e}")
            raise HTTPException(status_code=422, detail=f"Validation error: {str(e)}")
        
        logger.info(f"Creating task with data: {task.dict()}")
        
        # Auto-assign to current user if not specified
        if not task.assigned_to_id:
            task.assigned_to_id = current_user.id
            logger.info(f"Auto-assigned task to current user: {current_user.id}")
        
        # Validate assigned_to_id
        assigned_user = db.query(User).filter(User.id == task.assigned_to_id).first()
        if not assigned_user:
            logger.error(f"User with id {task.assigned_to_id} not found")
            raise HTTPException(status_code=400, detail=f"User with id {task.assigned_to_id} not found")
        
        # Validate customer_id if provided
        if task.customer_id:
            from app.models.customer import Customer
            customer = db.query(Customer).filter(Customer.id == task.customer_id).first()
            if not customer:
                logger.error(f"Customer with id {task.customer_id} not found")
                raise HTTPException(status_code=400, detail=f"Customer with id {task.customer_id} not found")
        
        # Create task
        task_data = task.dict()
        logger.info(f"Creating task with final data: {task_data}")
        
        db_task = Task(**task_data)
        db.add(db_task)
        db.commit()
        db.refresh(db_task)
        
        logger.info(f"Task created successfully with id: {db_task.id}")
        return db_task
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Unexpected error creating task: {str(e)}")
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

@router.get("/{task_id}", response_model=TaskResponse)
def get_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@router.put("/{task_id}", response_model=TaskResponse)
async def update_task(
    task_id: int,
    request: Request,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    try:
        # Get raw body for debugging
        body = await request.body()
        logger.info(f"Raw update request body: {body.decode()}")
        
        # Parse the request manually to catch validation errors
        try:
            import json
            raw_data = json.loads(body.decode())
            logger.info(f"Parsed JSON data for update: {raw_data}")
            
            # Validate with Pydantic
            task_update = TaskUpdate(**raw_data)
            logger.info(f"TaskUpdate validation successful: {task_update.dict()}")
            
        except json.JSONDecodeError as e:
            logger.error(f"JSON decode error in update: {e}")
            raise HTTPException(status_code=400, detail=f"Invalid JSON: {str(e)}")
        except Exception as e:
            logger.error(f"Pydantic validation error in update: {e}")
            raise HTTPException(status_code=422, detail=f"Validation error: {str(e)}")
        
        # Find the task
        task = db.query(Task).filter(Task.id == task_id).first()
        if not task:
            raise HTTPException(status_code=404, detail="Task not found")
        
        # Update task fields
        update_data = task_update.dict(exclude_unset=True)
        logger.info(f"Update data (excluding unset): {update_data}")
        
        for field, value in update_data.items():
            if hasattr(task, field):
                setattr(task, field, value)
                logger.info(f"Updated field {field} to {value}")
        
        # Update status if completed
        if 'is_completed' in update_data and update_data['is_completed']:
            from app.models.task import TaskStatus
            task.status = TaskStatus.COMPLETED
            logger.info("Set status to COMPLETED due to is_completed=True")
        
        db.commit()
        db.refresh(task)
        logger.info(f"Task {task_id} updated successfully")
        return task
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Unexpected error updating task: {str(e)}")
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

@router.delete("/{task_id}")
def delete_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    db.delete(task)
    db.commit()
    return {"message": "Task deleted successfully"}

@router.get("/debug/users")
def debug_users(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Debug endpoint to see available users"""
    users = db.query(User).all()
    return {
        "current_user": {
            "id": current_user.id,
            "email": current_user.email,
            "full_name": current_user.full_name
        },
        "all_users": [
            {
                "id": user.id,
                "email": user.email,
                "full_name": user.full_name,
                "is_active": user.is_active
            } for user in users
        ]
    }

@router.post("/debug/validate")
def debug_validate_task(
    task: TaskCreate,
    current_user: User = Depends(get_current_active_user)
):
    """Debug endpoint to validate task data without saving"""
    return {
        "message": "Task data is valid",
        "received_data": task.dict(),
        "current_user_id": current_user.id
    }
