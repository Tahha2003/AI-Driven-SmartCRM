# SmartCRM – Quick Start Guide 🚀

Get your AI-powered CRM running in under 5 minutes with Docker!

## 📋 Prerequisites

- **Docker Desktop** – installed and running ([Download here](https://www.docker.com/products/docker-desktop/))
- **4GB RAM** – minimum system requirement
- **Ports 3000, 8000, 5432** – must be available (or modify docker-compose.yml)

---

## 🚀 Step 1: Get the Code

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd AI-Driven-SmartCRM
   ```

2. **Verify Docker is running:**
   ```bash
   docker --version
   docker-compose --version
   ```

---

## ⚡ Step 2: Launch Everything (One Command!)

Execute this single command to start all services:

```bash
docker-compose up --build
```

**What happens behind the scenes:**
- 🐘 **PostgreSQL Database** starts with health checks
- 🚀 **FastAPI Backend** launches with auto-reload enabled  
- ⚛️ **React Frontend** builds and serves with Vite
- 🔄 **Service Dependencies** ensure proper startup order

**⏱️ First run:** Takes 2-5 minutes for Docker image pulls and dependency installation.

**✅ Success indicators to watch for:**
- `smartcrm_db` → "database system is ready to accept connections"
- `smartcrm_backend` → "Application startup complete"  
- `smartcrm_frontend` → "VITE ready in [X] ms"

---

## 🔍 Step 3: Verify All Services

Open these URLs to confirm everything is working:

| Service | URL | Expected Result |
|---------|-----|-----------------|
| **🎨 Frontend App** | http://localhost:3000 | SmartCRM login page |
| **🔧 Backend API** | http://localhost:8000 | JSON response with API info |
| **📚 API Documentation** | http://localhost:8000/docs | Interactive Swagger UI |
| **🗄️ Database** | localhost:5432 | Auto-configured (no browser access) |

---

## 👤 Step 4: Create Your Admin User

**Method A: Swagger UI (Recommended)**

1. **Open API Documentation:** http://localhost:8000/docs
2. **Find the registration endpoint:** Scroll to `POST /api/auth/register`
3. **Click "Try it out"** and enter this data:
   ```json
   {
     "email": "admin@smartcrm.com",
     "password": "admin123",
     "full_name": "CRM Administrator", 
     "role": "admin"
   }
   ```
4. **Click "Execute"** and look for a 200 response

**Method B: Command Line**
```bash
curl -X POST "http://localhost:8000/api/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "admin@smartcrm.com",
    "password": "admin123", 
    "full_name": "CRM Administrator",
    "role": "admin"
  }'
```

**✅ Success:** You'll see a JSON response with user details  
**❌ Error "Email already registered":** User exists, proceed to Step 5

---

## 🎉 Step 5: Login & Explore

1. **Navigate to:** http://localhost:3000/login
2. **Enter credentials:**
   - **Email:** `admin@smartcrm.com`
   - **Password:** `admin123`
3. **Click "Sign in"**

**🎯 You'll be redirected to the Dashboard with:**
- Real-time CRM metrics and analytics
- Quick access to customers, leads, and pipeline
- AI insights and recommendations panel

---

## 🧭 Step 6: Explore Key Features

### 📊 Dashboard
- View real-time metrics and KPIs
- Monitor lead conversion rates
- Check AI insights for high-risk customers

### 👥 Customers  
- Add customer profiles with contact information
- View AI-calculated churn risk scores
- Track interaction history and notes

### 🎯 Leads
- Create leads and see automatic AI scoring (0-100)
- Track lead sources and conversion rates
- Convert qualified leads to customers

### 💼 Pipeline
- Drag-and-drop deals through sales stages
- Set expected revenue and probability
- Monitor deal progression and forecasts

### ✅ Tasks
- Create and assign follow-up tasks
- Set priorities and due dates
- Link tasks to specific customers

### 🤖 AI Features
- **Lead Scoring:** Automatic 0-100 scoring based on ML
- **Sentiment Analysis:** Analyze customer communication tone
- **Churn Prediction:** Identify at-risk customers
- **Sales Assistant:** Generate follow-up content

---

## 🛠️ Troubleshooting

### Common Issues & Solutions

| Issue | Solution |
|-------|----------|
| **Port conflicts** | Stop services using ports 3000/8000/5432 or modify `docker-compose.yml` |
| **Docker not running** | Start Docker Desktop and wait for it to fully initialize |
| **Database connection errors** | Check logs: `docker-compose logs db` |
| **Frontend won't load** | Clear browser cache, check: `docker-compose logs frontend` |
| **API errors** | Verify backend: `docker-compose logs backend` |
| **Login fails** | Ensure exact email/password match from registration |

### 🔧 Advanced Troubleshooting

**View service logs:**
```bash
# All services
docker-compose logs

# Specific service
docker-compose logs backend
docker-compose logs frontend
docker-compose logs db
```

**Restart services:**
```bash
# Restart all
docker-compose restart

# Restart specific service
docker-compose restart backend
```

**Clean restart (removes data):**
```bash
docker-compose down -v
docker-compose up --build
```

---

## 🛑 Stopping the Application

**Graceful shutdown:**
```bash
# In the terminal where docker-compose is running
Ctrl+C

# Or from another terminal
docker-compose down
```

**Complete cleanup (removes database data):**
```bash
docker-compose down -v
```

---

## 🚀 Next Steps

### 🎯 Immediate Actions
1. **Customize Settings** - Edit `docker-compose.yml` for your environment
2. **Add Sample Data** - Create customers, leads, and deals to test features
3. **Explore API** - Use Swagger UI to understand all endpoints
4. **Test AI Features** - Try lead scoring and sentiment analysis

### 📚 Learn More
- **[API Documentation](docs/api_docs.md)** - Complete endpoint reference
- **[Architecture Guide](docs/architecture.md)** - System design and components
- **[Production Deployment](#)** - Scale for production use

### 🔧 Development Setup
If you want to develop locally without Docker:

**Backend:**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

**Frontend:**
```bash
cd frontend
npm install
npm run dev
```

---

## 📞 Support & Community

- **Issues:** Report bugs and feature requests on GitHub
- **Documentation:** Complete guides in the `/docs` folder
- **API Reference:** Interactive docs at http://localhost:8000/docs

---

## ✅ Quick Checklist

- [ ] Docker Desktop installed and running
- [ ] Repository cloned locally
- [ ] `docker-compose up --build` executed successfully
- [ ] All services accessible (ports 3000, 8000, 8000/docs)
- [ ] Admin user created via Swagger UI
- [ ] Successfully logged into frontend
- [ ] Dashboard loads with metrics
- [ ] Explored customers, leads, pipeline, and tasks

**🎉 Congratulations! Your AI-powered CRM is ready to transform your customer relationships!**

---

*Need help? Check the troubleshooting section above or review the logs for specific error messages.*