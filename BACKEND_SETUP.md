# CAFlow Backend Setup & Run Guide

## Prerequisites

- Python 3.10+
- PostgreSQL 14+
- pip

## Installation

### 1. Clone and setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure database

Create `.env` file:

```env
DATABASE_URL=postgresql://user:password@localhost:5432/caflow_db
SECRET_KEY=your-secret-key-here-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7
DEBUG=True
```

### 4. Create database

```bash
creatdb -U postgres caflow_db
```

### 5. Run migrations

```bash
alembic upgrade head
```

### 6. Start backend

```bash
python main.py
```

Backend will run on `http://localhost:8000`

## API Documentation

Visit `http://localhost:8000/docs` (Swagger UI)

## Key Endpoints

### Authentication
- `POST /api/v1/auth/register` - Register user
- `POST /api/v1/auth/login` - Login
- `GET /api/v1/auth/me` - Get current user

### Clients
- `GET /api/v1/clients` - List clients
- `POST /api/v1/clients` - Create client
- `GET /api/v1/clients/{id}` - Get client
- `PUT /api/v1/clients/{id}` - Update client
- `DELETE /api/v1/clients/{id}` - Archive client

### Engagements
- `GET /api/v1/engagements` - List engagements
- `POST /api/v1/engagements` - Create engagement
- `GET /api/v1/engagements/{id}` - Get engagement
- `PUT /api/v1/engagements/{id}` - Update engagement

### Requirements
- `GET /api/v1/requirements` - List requirements
- `POST /api/v1/requirements/generate` - Generate LR

### Documents
- `GET /api/v1/documents` - List documents
- `POST /api/v1/documents/upload` - Upload document

### Queries
- `GET /api/v1/queries` - List queries
- `POST /api/v1/queries` - Create query

### AI Agents
- `POST /api/v1/ai/generate-lr` - Generate LR using AI
- `POST /api/v1/ai/analyze-document` - Analyze document
- `POST /api/v1/ai/audit-ledger` - Audit ledger
