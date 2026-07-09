# CAFlow - Complete Setup Instructions

## 🚀 Quick Start

### Option 1: Docker (Recommended)

```bash
cd CAFlow
docker-compose up -d
```

This will start:
- PostgreSQL database (port 5432)
- FastAPI backend (port 8000)
- Next.js frontend (port 3000)

### Option 2: Manual Setup

#### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cat > .env << EOF
DATABASE_URL=postgresql://caflow_user:caflow_password@localhost:5432/caflow_db
SECRET_KEY=your-super-secret-key-change-this-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7
DEBUG=True
EOF

# Create database (PostgreSQL must be running)
creatdb -U postgres caflow_db

# Start backend
python main.py
```

Backend runs on: `http://localhost:8000`

#### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Create .env.local
echo 'NEXT_PUBLIC_API_URL=http://localhost:8000' > .env.local

# Start development server
npm run dev
```

Frontend runs on: `http://localhost:3000`

## 📋 Default Credentials

After setup, register a new account or use:
- **Email**: test@caflow.com
- **Password**: password123

## 🔗 Important URLs

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs (Swagger)**: http://localhost:8000/docs
- **API ReDoc**: http://localhost:8000/redoc

## 📚 API Endpoints

### Authentication
```bash
# Register
POST /api/v1/auth/register
{
  "email": "user@example.com",
  "full_name": "User Name",
  "phone": "+91 9999999999",
  "password": "securepassword"
}

# Login
POST /api/v1/auth/login
{
  "email": "user@example.com",
  "password": "securepassword"
}

# Get Current User
GET /api/v1/auth/me
```

### Clients
```bash
# List clients
GET /api/v1/clients

# Create client
POST /api/v1/clients
{
  "name": "ABC Pvt Ltd",
  "entity_type": "pvt_limited",
  "pan": "AAABR5055K",
  "gstin": "27AADCR5055K1Z0",
  "email": "client@example.com"
}

# Get client
GET /api/v1/clients/{id}

# Update client
PUT /api/v1/clients/{id}

# Delete client
DELETE /api/v1/clients/{id}
```

### Engagements
```bash
# List engagements
GET /api/v1/engagements

# Create engagement
POST /api/v1/engagements
{
  "client_id": 1,
  "engagement_type": "statutory_audit",
  "financial_year": "2024-25",
  "due_date": "2024-06-30"
}

# Get engagement
GET /api/v1/engagements/{id}

# Update engagement
PUT /api/v1/engagements/{id}
```

### Requirements/LR
```bash
# Generate LR
POST /api/v1/requirements/generate
{
  "engagement_id": 1,
  "client_id": 1
}

# List requirements
GET /api/v1/requirements?engagement_id=1
```

### AI Endpoints
```bash
# Generate LR using AI
POST /api/v1/ai/generate-lr
{
  "engagement_id": 1,
  "engagement_type": "statutory_audit"
}

# Analyze document
POST /api/v1/ai/analyze-document
Form Data: document (file)

# Audit ledger
POST /api/v1/ai/audit-ledger
{
  "ledger_data": [...]
}
```

## 🗄️ Database Schema

Key tables:
- `users` - User authentication
- `clients` - Client master
- `engagements` - Engagement tracking
- `documents` - Document management
- `requirements` - LR items
- `tasks` - Task tracking
- `queries` - Query management
- `reviews` - Review workflows
- `audit_areas` - Audit classification
- `working_papers` - WP tracking
- `controls` - Control testing
- `risks` - Risk assessment
- `evidence` - Evidence chain
- `templates` - Template management
- `rules` - Rule engine
- `billing` - Billing records
- `notices` - Notice management
- `compliance_calendar` - Compliance tracking

## 🧪 Testing

### Run Backend Tests
```bash
cd backend
pytest tests/
```

### Run Frontend Tests
```bash
cd frontend
npm test
```

## 🔧 Project Structure

```
CAFlow/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   └── routes/         # API endpoints
│   │   ├── models/             # Database models
│   │   ├── schemas/            # Pydantic schemas
│   │   ├── services/           # Business logic
│   │   ├── agents/             # AI agents
│   │   └── core/               # Config & security
│   ├── migrations/             # Alembic migrations
│   ├── tests/                  # Test files
│   ├── main.py                 # App entry point
│   └── requirements.txt        # Dependencies
│
├── frontend/
│   ├── app/
│   │   ├── auth/               # Auth pages
│   │   └── dashboard/          # Dashboard pages
│   ├── components/
│   │   ├── ui/                 # UI components
│   │   └── layout/             # Layout components
│   ├── lib/
│   │   ├── api/                # API integration
│   │   └── store/              # State management
│   ├── public/                 # Static assets
│   └── package.json            # Dependencies
│
├── docker-compose.yml          # Docker setup
├── README.md                   # Main documentation
├── SETUP.md                    # Setup guide
├── BACKEND_SETUP.md           # Backend details
└── FRONTEND_SETUP.md          # Frontend details
```

## 🚀 Deployment

### Backend Deployment (Railway/Render)

1. Push code to GitHub
2. Connect repository to Railway/Render
3. Set environment variables
4. Deploy

### Frontend Deployment (Vercel)

1. Connect GitHub repo to Vercel
2. Set `NEXT_PUBLIC_API_URL` to production backend URL
3. Deploy

## 🐛 Troubleshooting

### Port Already in Use
```bash
# Kill process on port
lsof -ti:8000 | xargs kill -9  # Backend
lsof -ti:3000 | xargs kill -9  # Frontend
```

### Database Connection Error
- Ensure PostgreSQL is running
- Check credentials in `.env`
- Verify database exists: `psql -U postgres -l`

### CORS Errors
- Ensure `NEXT_PUBLIC_API_URL` matches backend URL
- Check CORS settings in `main.py`

### Token Expiration
- Tokens expire after 30 minutes (configurable)
- Use refresh token to get new access token

## 📖 Documentation

- **API Documentation**: Visit `/docs` on backend
- **README**: See `README.md`
- **Backend Setup**: See `BACKEND_SETUP.md`
- **Frontend Setup**: See `FRONTEND_SETUP.md`

## 💡 Features

### Current
✅ User authentication (JWT)
✅ Client management
✅ Engagement tracking
✅ Document management
✅ Requirement list generation (AI)
✅ Task tracking
✅ Query management
✅ Review workflows
✅ Dashboard with analytics
✅ Responsive UI

### Coming Soon
⏳ GST compliance module
⏳ Tax audit module
⏳ Payroll processing
⏳ Advanced reporting
⏳ Mobile app
⏳ Real-time collaboration
⏳ Third-party integrations

## 📞 Support

For issues or questions:
1. Check existing GitHub issues
2. Create a new issue with details
3. Include error logs and steps to reproduce

## 📄 License

MIT License - Free to use personally and commercially

## 👨‍💻 Built by

Copilot with ❤️ for Chartered Accountants

---

**Last Updated**: 2026-07-09
**Version**: 1.0.0
