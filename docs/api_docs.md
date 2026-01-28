# SmartCRM API Documentation

Base URL: `http://localhost:8000`

## Authentication

All endpoints (except `/api/auth/login` and `/api/auth/register`) require authentication via JWT token.

### Headers
```
Authorization: Bearer <token>
Content-Type: application/json
```

---

## Authentication Endpoints

### Register User
```http
POST /api/auth/register
```

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "password123",
  "full_name": "John Doe",
  "role": "sales_agent"
}
```

**Response:**
```json
{
  "id": 1,
  "email": "user@example.com",
  "full_name": "John Doe",
  "role": "sales_agent",
  "is_active": true,
  "created_at": "2024-01-01T00:00:00"
}
```

### Login
```http
POST /api/auth/login
```

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "password123"
}
```

**Response:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### Get Current User
```http
GET /api/auth/me
```

**Response:**
```json
{
  "id": 1,
  "email": "user@example.com",
  "full_name": "John Doe",
  "role": "sales_agent",
  "is_active": true,
  "created_at": "2024-01-01T00:00:00"
}
```

---

## Customer Endpoints

### List Customers
```http
GET /api/customers?skip=0&limit=100
```

**Response:**
```json
[
  {
    "id": 1,
    "name": "Acme Corp",
    "email": "contact@acme.com",
    "phone": "+1234567890",
    "company": "Acme Corporation",
    "status": "active",
    "churn_risk_score": 25,
    "assigned_to_id": 1,
    "created_at": "2024-01-01T00:00:00",
    "updated_at": "2024-01-01T00:00:00"
  }
]
```

### Create Customer
```http
POST /api/customers
```

**Request Body:**
```json
{
  "name": "Acme Corp",
  "email": "contact@acme.com",
  "phone": "+1234567890",
  "company": "Acme Corporation",
  "status": "active",
  "notes": "Important client",
  "assigned_to_id": 1
}
```

### Get Customer
```http
GET /api/customers/{id}
```

### Update Customer
```http
PUT /api/customers/{id}
```

**Request Body:**
```json
{
  "name": "Updated Name",
  "status": "inactive"
}
```

### Delete Customer
```http
DELETE /api/customers/{id}
```

---

## Lead Endpoints

### List Leads
```http
GET /api/leads?skip=0&limit=100
```

**Response:**
```json
[
  {
    "id": 1,
    "name": "John Smith",
    "email": "john@example.com",
    "phone": "+1234567890",
    "company": "Tech Inc",
    "source": "website",
    "status": "new",
    "ai_score": 75.5,
    "expected_value": 5000.0,
    "customer_id": null,
    "assigned_to_id": 1,
    "created_at": "2024-01-01T00:00:00"
  }
]
```

### Create Lead
```http
POST /api/leads
```

**Request Body:**
```json
{
  "name": "John Smith",
  "email": "john@example.com",
  "phone": "+1234567890",
  "company": "Tech Inc",
  "source": "website",
  "status": "new",
  "expected_value": 5000.0,
  "notes": "Interested in enterprise plan",
  "assigned_to_id": 1
}
```

**Note:** AI score is automatically calculated on creation.

### Convert Lead to Customer
```http
POST /api/leads/{id}/convert
```

**Response:**
```json
{
  "id": 1,
  "status": "converted",
  "customer_id": 5,
  ...
}
```

---

## Pipeline Endpoints

### List Pipeline Deals
```http
GET /api/pipeline?skip=0&limit=100
```

**Response:**
```json
[
  {
    "id": 1,
    "title": "Enterprise Deal",
    "stage": "proposal",
    "expected_revenue": 50000.0,
    "probability": 60,
    "customer_id": 1,
    "assigned_to_id": 1,
    "closed_at": null,
    "created_at": "2024-01-01T00:00:00"
  }
]
```

### Get Deals by Stage
```http
GET /api/pipeline/by-stage/{stage}
```

**Stages:** `new_lead`, `contacted`, `proposal`, `negotiation`, `closed`

### Create Pipeline Deal
```http
POST /api/pipeline
```

**Request Body:**
```json
{
  "title": "Enterprise Deal",
  "stage": "new_lead",
  "expected_revenue": 50000.0,
  "probability": 60,
  "customer_id": 1,
  "assigned_to_id": 1,
  "notes": "High priority deal"
}
```

### Update Pipeline Deal
```http
PUT /api/pipeline/{id}
```

**Request Body:**
```json
{
  "stage": "negotiation",
  "probability": 75
}
```

**Note:** If stage is changed to `closed`, `closed_at` is automatically set.

---

## Task Endpoints

### List Tasks
```http
GET /api/tasks?skip=0&limit=100
```

**Response:**
```json
[
  {
    "id": 1,
    "title": "Follow up with client",
    "description": "Call to discuss proposal",
    "priority": "high",
    "status": "pending",
    "due_date": "2024-01-15T00:00:00",
    "is_completed": false,
    "customer_id": 1,
    "assigned_to_id": 1,
    "created_at": "2024-01-01T00:00:00"
  }
]
```

### Create Task
```http
POST /api/tasks
```

**Request Body:**
```json
{
  "title": "Follow up with client",
  "description": "Call to discuss proposal",
  "priority": "high",
  "status": "pending",
  "due_date": "2024-01-15T00:00:00",
  "customer_id": 1,
  "assigned_to_id": 1
}
```

### Update Task
```http
PUT /api/tasks/{id}
```

**Request Body:**
```json
{
  "status": "completed",
  "is_completed": true
}
```

---

## AI Endpoints

### Analyze Sentiment
```http
POST /api/ai/sentiment
```

**Request Body:**
```json
{
  "text": "I'm very happy with the service!"
}
```

**Response:**
```json
{
  "sentiment": "positive",
  "polarity": 0.8,
  "confidence": 0.8
}
```

### Predict Churn
```http
POST /api/ai/churn-prediction
```

**Request Body:**
```json
{
  "customer_data": {
    "last_interaction_days": 45,
    "total_interactions": 5,
    "status": "active",
    "last_sentiment_polarity": 0.2
  }
}
```

**Response:**
```json
{
  "churn_risk_score": 40,
  "risk_level": "medium"
}
```

### Generate Sales Content
```http
POST /api/ai/sales-assistant
```

**Request Body:**
```json
{
  "prompt": "Write a follow-up email",
  "context": {
    "days_since_contact": 5,
    "customer_name": "John Doe"
  }
}
```

**Response:**
```json
{
  "content": "Subject: Following Up on Our Conversation\n\nDear John Doe,\n..."
}
```

### Get Lead Score Features
```http
GET /api/ai/lead-score-features
```

**Response:**
```json
{
  "features": [
    {"name": "Lead Source", "importance": 0.35},
    {"name": "Expected Value", "importance": 0.40},
    {"name": "Company Information", "importance": 0.25}
  ]
}
```

---

## Analytics Endpoints

### Dashboard Statistics
```http
GET /api/analytics/dashboard
```

**Response:**
```json
{
  "customers": {
    "total": 150,
    "active": 120,
    "inactive": 30
  },
  "leads": {
    "total": 200,
    "converted": 50,
    "conversion_rate": 25.0
  },
  "revenue": {
    "total_expected": 500000.0,
    "closed": 200000.0,
    "monthly": 50000.0
  },
  "lead_sources": {
    "website": 80,
    "email": 60,
    "ads": 40,
    "referral": 20
  },
  "pipeline_stages": {
    "new_lead": 10,
    "contacted": 15,
    "proposal": 8,
    "negotiation": 5,
    "closed": 12
  },
  "tasks": {
    "total": 100,
    "completed": 70,
    "pending": 30
  },
  "ai_insights": {
    "high_risk_customers": 5,
    "high_score_leads": 25
  }
}
```

### Revenue Trend
```http
GET /api/analytics/revenue-trend?days=30
```

**Response:**
```json
{
  "period_days": 30,
  "revenue_by_date": {
    "2024-01-01": 5000.0,
    "2024-01-02": 7500.0,
    ...
  },
  "total_revenue": 150000.0
}
```

---

## Error Responses

All endpoints may return the following error responses:

### 401 Unauthorized
```json
{
  "detail": "Could not validate credentials"
}
```

### 403 Forbidden
```json
{
  "detail": "Not enough permissions"
}
```

### 404 Not Found
```json
{
  "detail": "Resource not found"
}
```

### 422 Validation Error
```json
{
  "detail": [
    {
      "loc": ["body", "email"],
      "msg": "field required",
      "type": "value_error.missing"
    }
  ]
}
```

---

## Rate Limiting

Currently, there are no rate limits implemented. In production, consider implementing rate limiting to prevent abuse.

## Pagination

List endpoints support pagination via query parameters:
- `skip`: Number of records to skip (default: 0)
- `limit`: Maximum number of records to return (default: 100, max: 1000)
