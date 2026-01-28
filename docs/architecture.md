# SmartCRM Architecture Documentation

## System Overview

SmartCRM is a full-stack AI-driven Customer Relationship Management platform built with modern technologies and best practices.

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                        Frontend (React)                      │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐    │
│  │ Dashboard│  │Customers │  │  Leads   │  │ Pipeline │    │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘    │
│                                                              │
│  ┌──────────┐  ┌──────────┐  ┌──────────────────────────┐   │
│  │  Tasks   │  │Analytics │  │   AI Features (UI)       │   │
│  └──────────┘  └──────────┘  └──────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
                            │
                            │ HTTP/REST API
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                    Backend (FastAPI)                         │
│  ┌──────────────────────────────────────────────────────┐  │
│  │              API Gateway / Router                      │  │
│  └──────────────────────────────────────────────────────┘  │
│                                                             │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │ Auth Service │  │ CRM Service  │  │ AI Service   │     │
│  │              │  │              │  │              │     │
│  │ - JWT        │  │ - Customers  │  │ - Lead Score │     │
│  │ - RBAC       │  │ - Leads     │  │ - Sentiment  │     │
│  │              │  │ - Pipeline  │  │ - Churn      │     │
│  │              │  │ - Tasks     │  │ - Content    │     │
│  └──────────────┘  └──────────────┘  └──────────────┘     │
│                                                             │
│  ┌──────────────────────────────────────────────────────┐  │
│  │              Analytics Service                        │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                            │
                            │ SQLAlchemy ORM
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                  Database (PostgreSQL)                     │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐  │
│  │  Users   │  │Customers │  │  Leads   │  │ Pipeline │  │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘  │
│                                                             │
│  ┌──────────┐                                              │
│  │  Tasks   │                                              │
│  └──────────┘                                              │
└─────────────────────────────────────────────────────────────┘
```

## Technology Stack

### Frontend
- **React 18**: Modern UI library
- **React Router**: Client-side routing
- **Tailwind CSS**: Utility-first CSS framework
- **Recharts**: Data visualization library
- **React Beautiful DnD**: Drag-and-drop functionality
- **Axios**: HTTP client
- **Vite**: Build tool and dev server

### Backend
- **FastAPI**: High-performance Python web framework
- **SQLAlchemy**: ORM for database operations
- **PostgreSQL**: Relational database
- **JWT**: Authentication tokens
- **Pydantic**: Data validation

### AI/ML
- **Scikit-learn**: Machine learning models
- **TextBlob**: Natural language processing
- **NumPy/Pandas**: Data manipulation

## Database Schema

### Users Table
- `id`: Primary key
- `email`: Unique email address
- `hashed_password`: Bcrypt hashed password
- `full_name`: User's full name
- `role`: Enum (admin, sales_agent, support_agent, manager)
- `is_active`: Boolean flag
- `created_at`, `updated_at`: Timestamps

### Customers Table
- `id`: Primary key
- `name`, `email`, `phone`, `company`: Contact information
- `status`: Enum (lead, active, inactive)
- `churn_risk_score`: AI-calculated risk (0-100)
- `assigned_to_id`: Foreign key to Users
- `notes`: Text field
- `created_at`, `updated_at`: Timestamps

### Leads Table
- `id`: Primary key
- `name`, `email`, `phone`, `company`: Contact information
- `source`: Enum (website, email, ads, referral, other)
- `status`: Enum (new, contacted, qualified, converted, lost)
- `ai_score`: AI-calculated lead score (0-100)
- `expected_value`: Expected revenue
- `customer_id`: Foreign key (if converted)
- `assigned_to_id`: Foreign key to Users
- `notes`: Text field
- `created_at`, `updated_at`: Timestamps

### Pipeline Deals Table
- `id`: Primary key
- `title`: Deal name
- `stage`: Enum (new_lead, contacted, proposal, negotiation, closed)
- `expected_revenue`: Expected deal value
- `probability`: Success probability (0-100%)
- `customer_id`: Foreign key to Customers
- `assigned_to_id`: Foreign key to Users
- `closed_at`: Timestamp when deal closed
- `notes`: Text field
- `created_at`, `updated_at`: Timestamps

### Tasks Table
- `id`: Primary key
- `title`, `description`: Task details
- `priority`: Enum (low, medium, high, urgent)
- `status`: Enum (pending, in_progress, completed, cancelled)
- `due_date`: Optional deadline
- `is_completed`: Boolean flag
- `customer_id`: Optional foreign key to Customers
- `assigned_to_id`: Foreign key to Users
- `created_at`, `updated_at`: Timestamps

## API Architecture

### Authentication Flow
1. User submits credentials to `/api/auth/login`
2. Backend validates and returns JWT token
3. Frontend stores token in localStorage
4. All subsequent requests include token in Authorization header
5. Backend validates token on each request

### Role-Based Access Control (RBAC)
- **Admin**: Full access to all resources
- **Manager**: Access to team data and analytics
- **Sales Agent**: Access to assigned customers, leads, and deals
- **Support Agent**: Access to customer support features

### API Endpoints

#### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login and get token
- `GET /api/auth/me` - Get current user info

#### Customers
- `GET /api/customers` - List all customers
- `POST /api/customers` - Create customer
- `GET /api/customers/{id}` - Get customer details
- `PUT /api/customers/{id}` - Update customer
- `DELETE /api/customers/{id}` - Delete customer

#### Leads
- `GET /api/leads` - List all leads
- `POST /api/leads` - Create lead (with AI scoring)
- `GET /api/leads/{id}` - Get lead details
- `PUT /api/leads/{id}` - Update lead
- `POST /api/leads/{id}/convert` - Convert lead to customer
- `DELETE /api/leads/{id}` - Delete lead

#### Pipeline
- `GET /api/pipeline` - List all deals
- `GET /api/pipeline/by-stage/{stage}` - Get deals by stage
- `POST /api/pipeline` - Create deal
- `PUT /api/pipeline/{id}` - Update deal (including stage change)
- `DELETE /api/pipeline/{id}` - Delete deal

#### Tasks
- `GET /api/tasks` - List all tasks
- `POST /api/tasks` - Create task
- `PUT /api/tasks/{id}` - Update task
- `DELETE /api/tasks/{id}` - Delete task

#### AI Services
- `POST /api/ai/sentiment` - Analyze text sentiment
- `POST /api/ai/churn-prediction` - Predict customer churn
- `POST /api/ai/sales-assistant` - Generate sales content
- `GET /api/ai/lead-score-features` - Get feature importance

#### Analytics
- `GET /api/analytics/dashboard` - Get dashboard statistics
- `GET /api/analytics/revenue-trend` - Get revenue trend data

## AI Features Implementation

### 1. Lead Scoring
- **Model**: Random Forest Classifier
- **Features**:
  - Lead source (encoded)
  - Expected value (normalized)
  - Company information (boolean)
- **Output**: Score 0-100

### 2. Sentiment Analysis
- **Library**: TextBlob
- **Input**: Customer messages, support tickets
- **Output**: Sentiment (positive/neutral/negative) with polarity score

### 3. Churn Prediction
- **Features**:
  - Days since last interaction
  - Total interactions
  - Customer status
  - Last sentiment polarity
- **Output**: Risk score 0-100

### 4. Sales Assistant
- **Functionality**: Generate sales emails, follow-ups, meeting summaries
- **Implementation**: Template-based (can be extended with GPT API)

## Security

### Authentication
- JWT tokens with expiration
- Password hashing using bcrypt
- Token validation on every request

### Authorization
- Role-based access control
- Resource-level permissions
- Protected API endpoints

### Data Validation
- Pydantic schemas for request validation
- SQL injection prevention via SQLAlchemy ORM
- Input sanitization

## Deployment

### Development
- Frontend: Vite dev server (port 3000)
- Backend: Uvicorn (port 8000)
- Database: Local PostgreSQL

### Production
- Docker containers for frontend and backend
- PostgreSQL database container
- Docker Compose for orchestration
- Environment variables for configuration

## Scalability Considerations

1. **Database**: Indexed columns for fast queries
2. **Caching**: Can add Redis for session/token caching
3. **Load Balancing**: Multiple backend instances
4. **CDN**: Static assets via CDN
5. **AI Models**: Can be moved to separate microservice
6. **Background Jobs**: Celery for async tasks

## Future Enhancements

1. Real-time notifications (WebSockets)
2. Email integration
3. WhatsApp integration
4. Advanced ML models (TensorFlow/PyTorch)
5. Microservices architecture
6. GraphQL API option
7. Mobile app (React Native)
