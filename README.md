# CAFlow - Full-Stack CA Firm Operating System

**CAFlow** is an AI-powered, full-stack operating system for Chartered Accountants, designed to automate and centralize all aspects of CA work — from articleship through practice.

## What is CAFlow?

CAFlow transforms scattered Excel files, documents, queries, audit workpapers, and compliance tasks into one structured, review-ready, and exportable workflow.

### Core Features

- **Client Management** — Centralized client database with permanent files
- **Engagement Workflows** — Automated workflows for Audit, GST, Tax, ROC, Payroll, etc.
- **Requirement Lists** — AI-generated client-specific LR/IRL
- **Document Management** — Smart document mapping and tracking
- **Audit & Assurance** — Statutory audit, limited review, tax audit workflows
- **Control Assurance Studio** — IFC/IFCFR control testing and evidence chain
- **Tax Compliance** — ITR, Tax Audit, TDS/TCS, Form 15CA/CB
- **GST Module** — Return filing, reconciliation, review, audit
- **ROC/MCA Compliance** — AOC-4, MGT-7, Board meetings, Annual filings
- **Payroll Processing** — Salary TDS, PF/ESI, Form 16, F&F settlement
- **AI Workspace** — Intelligent agents for LR generation, document analysis, ledger audit
- **Query & Review Centre** — Centralized query management and reviewer workflows
- **Billing & Practice Management** — Fee tracking, invoicing, profitability
- **Templates & Rule Master** — Editable, version-controlled templates and rules
- **Reports & Analytics** — Comprehensive dashboards and reports

## Tech Stack

### Frontend
- **Framework**: Next.js 14+ (React)
- **Styling**: Tailwind CSS
- **UI Components**: ShadCN UI
- **Form Management**: React Hook Form + Zod
- **Tables**: TanStack Table
- **State Management**: Zustand
- **HTTP Client**: Axios

### Backend
- **Framework**: FastAPI (Python)
- **Database**: PostgreSQL
- **ORM**: SQLAlchemy
- **Authentication**: JWT + Bcrypt
- **File Processing**: pandas, openpyxl, pdfplumber, python-docx
- **AI Integration**: OpenAI/Gemini/Claude (optional)
- **Task Queue**: Celery + Redis (optional)

### Database
- **Primary**: PostgreSQL
- **Migrations**: Alembic
- **Schema**: Comprehensive relational design

### File Storage
- **Local**: File system storage (development)
- **Production**: Supabase Storage / AWS S3

### Deployment
- **Frontend**: Vercel (free tier)
- **Backend**: Railway / Render (free tier)
- **Database**: Supabase (free tier)

## Project Structure

```
CAFlow/
├── frontend/              # Next.js application
│   ├── app/              # App router
│   ├── components/       # React components
│   ├── lib/             # Utilities
│   ├── hooks/           # Custom hooks
│   ├── public/          # Static assets
│   └── package.json
├── backend/              # FastAPI application
│   ├── app/
│   │   ├── api/         # API endpoints
│   │   ├── models/      # Database models
│   │   ├── schemas/     # Pydantic schemas
│   │   ├── services/    # Business logic
│   │   ├── agents/      # AI agents
│   │   └── core/        # Core config
│   ├── migrations/       # Database migrations
│   ├── requirements.txt
│   └── main.py
├── database/             # Database schema
│   └── schema.sql
├── docs/                 # Documentation
└── docker-compose.yml    # Local development setup
```

## Installation & Setup

### Prerequisites
- Node.js 18+ and npm/yarn
- Python 3.10+
- PostgreSQL 14+
- Git

### Quick Start (Local Development)

```bash
# Clone the repository
git clone https://github.com/cachaitanyaverma-rgb/CAFlow.git
cd CAFlow

# Setup Backend
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt

# Setup Frontend
cd ../frontend
npm install

# Start Backend
cd ../backend
python main.py
# Backend runs on http://localhost:8000

# Start Frontend (in new terminal)
cd frontend
npm run dev
# Frontend runs on http://localhost:3000
```

### Using Docker

```bash
docker-compose up -d
```

## Modules Overview

### 1. Dashboard
- Active clients, engagements, pending items
- Quick action buttons
- Performance metrics

### 2. Clients
- Complete client database
- Permanent file management
- Engagement history

### 3. Engagements
- Engagement types (Audit, Tax, GST, ROC, Payroll, etc.)
- Automated workflow generation
- Team assignment and tracking

### 4. Documents
- Smart document upload and versioning
- Auto-tagging and mapping
- Evidence linking

### 5. Requirements/LR
- AI-generated requirement lists
- Template-based generation
- Status tracking and follow-ups

### 6. Tasks
- Task assignment and tracking
- Deadline management
- Team workload view

### 7. Queries
- Query generation and tracking
- Client communication
- Closure management

### 8. Audit & Assurance
- Statutory audit workflows
- Limited review processes
- Tax audit procedures
- Working paper automation

### 9. Control Assurance Studio
- SOP and RCM management
- Control testing workflows
- Evidence chain tracking
- Gap register generation

### 10. Tax Module
- ITR preparation
- Tax audit (Form 3CD)
- TDS/TCS compliance
- Form 15CA/CB

### 11. GST Module
- GSTR filing workflows
- Reconciliation (GSTR-1, 2B, 3B)
- ITC tracking
- RCM review

### 12. ROC/MCA Module
- Annual filing (AOC-4, MGT-7)
- Board meeting management
- Secretarial compliance
- Filing tracker

### 13. Payroll Module
- Salary processing review
- PF/ESI/PT compliance
- Form 16 generation
- F&F settlement

### 14. Notices & Litigation
- Notice management
- Reply drafting
- Evidence collection
- Hearing tracking

### 15. AI Workspace
- Intelligent agents for various tasks
- Document analysis
- Ledger audit
- Query generation
- Evidence extraction

### 16. Review Centre
- Pending review dashboard
- Reviewer workflows
- Approval management
- Override tracking

### 17. Templates
- Editable templates for all workflows
- Industry and engagement-specific templates
- Version control

### 18. Rules Master
- Engagement workflow rules
- Document requirements
- Due date calculations
- Threshold management

### 19. Reports & Analytics
- Comprehensive dashboards
- Custom reports
- Performance metrics
- Staff utilization

### 20. Billing & Practice Management
- Fee tracking
- Invoice generation
- Recovery tracking
- Profitability analysis

### 21. Settings
- User management
- Role and permissions
- System configuration
- Compliance calendar

## User Roles

- **Admin/Partner** — Full system access, billing, reports
- **Manager** — Review, approval, team management
- **Senior/Staff** — Preparation, document upload, query creation
- **Article** — Limited access for articleship phase
- **Client User** — Document upload, query response
- **Reviewer** — Review workflows only
- **Read-only User** — View-only access

## API Documentation

API documentation is available at `http://localhost:8000/docs` (Swagger UI) once the backend is running.

## Database Schema

Key tables:
- `users` — User accounts and authentication
- `clients` — Client master data
- `engagements` — Engagement records
- `documents` — File management
- `requirements` — LR/requirement items
- `tasks` — Work tasks
- `queries` — Query management
- `reviews` — Review workflows
- `audit_areas` — Audit classification
- `working_papers` — Working paper records
- `controls` — Control records
- `risks` — Risk assessment
- `evidence_links` — Evidence chain tracking
- `billing` — Billing and invoicing
- `templates` — Template management
- `rules` — Rule engine configuration

## Environment Variables

Create `.env` files in both `frontend/` and `backend/` directories:

### Backend (.env)
```
DATABASE_URL=postgresql://user:password@localhost:5432/caflow
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7
OPENAI_API_KEY=optional-api-key
GEMINI_API_KEY=optional-api-key
```

### Frontend (.env.local)
```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## Features Roadmap

### Phase 1 (MVP - Current)
- ✅ User authentication
- ✅ Client management
- ✅ Engagement workflows
- ✅ Document management
- ✅ Requirement list generation
- ✅ Task management
- ✅ Query management
- ✅ Basic audit module
- ✅ Review workflows
- ✅ Dashboard

### Phase 2
- GST reconciliation engine
- Advanced working paper automation
- Control assurance studio
- Ledger audit agent
- Tax audit module

### Phase 3
- ROC/MCA compliance automation
- Payroll processing
- Notice management system
- Advanced reporting
- Practice analytics

## Development Guidelines

### Frontend
- Use TypeScript for type safety
- Follow component-based architecture
- Use Tailwind CSS for styling
- Implement proper error handling
- Use React Query for API calls

### Backend
- Use FastAPI for REST APIs
- Implement proper validation with Pydantic
- Use SQLAlchemy ORM
- Follow async/await patterns
- Implement comprehensive error handling
- Add proper logging

## Contributing

This is a personal project. For modifications or extensions, feel free to fork and customize.

## License

MIT License - This is free software. Use it personally or commercially without restrictions.

## Support

For issues, questions, or feature requests, create an issue on GitHub.

## Roadmap

- [ ] Advanced AI integration
- [ ] Mobile app
- [ ] Real-time collaboration
- [ ] Advanced reporting engine
- [ ] Blockchain-based evidence chain
- [ ] Third-party integrations (Bank APIs, GST portal, ROC, TDS portal)

---

**Built with ❤️ for Chartered Accountants**
