import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from app.core.config import settings
from app.core.database import engine, Base
from app.api.routes import (
    auth,
    clients,
    engagements,
    documents,
    requirements,
    tasks,
    queries,
    reviews,
    audit_areas,
    working_papers,
    controls,
    risks,
    evidence,
    templates,
    rules,
    billing,
    reports,
    dashboard,
    ai_agents,
    users,
    compliance_calendar,
    notices,
)

# Create database tables
Base.metadata.create_all(bind=engine)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    print("🚀 CAFlow Application Starting...")
    yield
    # Shutdown
    print("🛑 CAFlow Application Shutting Down...")

app = FastAPI(
    title="CAFlow API",
    description="AI-powered CA Firm Operating System",
    version="1.0.0",
    lifespan=lifespan,
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Change in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Health Check
@app.get("/health")
def health_check():
    return {"status": "healthy", "version": "1.0.0"}

# Root endpoint
@app.get("/")
def read_root():
    return {
        "message": "Welcome to CAFlow - Full-Stack CA Firm Operating System",
        "docs": "/docs",
        "version": "1.0.0"
    }

# API Routes
app.include_router(auth.router, prefix="/api/v1/auth", tags=["Authentication"])
app.include_router(users.router, prefix="/api/v1/users", tags=["Users"])
app.include_router(clients.router, prefix="/api/v1/clients", tags=["Clients"])
app.include_router(engagements.router, prefix="/api/v1/engagements", tags=["Engagements"])
app.include_router(documents.router, prefix="/api/v1/documents", tags=["Documents"])
app.include_router(requirements.router, prefix="/api/v1/requirements", tags=["Requirements/LR"])
app.include_router(tasks.router, prefix="/api/v1/tasks", tags=["Tasks"])
app.include_router(queries.router, prefix="/api/v1/queries", tags=["Queries"])
app.include_router(reviews.router, prefix="/api/v1/reviews", tags=["Reviews"])
app.include_router(audit_areas.router, prefix="/api/v1/audit-areas", tags=["Audit Areas"])
app.include_router(working_papers.router, prefix="/api/v1/working-papers", tags=["Working Papers"])
app.include_router(controls.router, prefix="/api/v1/controls", tags=["Controls"])
app.include_router(risks.router, prefix="/api/v1/risks", tags=["Risks"])
app.include_router(evidence.router, prefix="/api/v1/evidence", tags=["Evidence"])
app.include_router(templates.router, prefix="/api/v1/templates", tags=["Templates"])
app.include_router(rules.router, prefix="/api/v1/rules", tags=["Rules"])
app.include_router(billing.router, prefix="/api/v1/billing", tags=["Billing"])
app.include_router(reports.router, prefix="/api/v1/reports", tags=["Reports"])
app.include_router(dashboard.router, prefix="/api/v1/dashboard", tags=["Dashboard"])
app.include_router(ai_agents.router, prefix="/api/v1/ai", tags=["AI Agents"])
app.include_router(compliance_calendar.router, prefix="/api/v1/compliance", tags=["Compliance Calendar"])
app.include_router(notices.router, prefix="/api/v1/notices", tags=["Notices"])

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )