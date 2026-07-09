# CAFlow - Complete Application Setup

## Quick Start with Docker

```bash
docker-compose up -d
```

This will start:
- PostgreSQL on port 5432
- Backend on port 8000
- Frontend on port 3000

## Manual Setup

### Backend

See `BACKEND_SETUP.md`

### Frontend

See `FRONTEND_SETUP.md`

## Database Schema

All tables are created automatically on first run. Key tables:

- `users` - User accounts
- `clients` - Client master data
- `engagements` - Engagement records
- `documents` - File management
- `requirements` - LR items
- `tasks` - Work tasks
- `queries` - Query management
- `reviews` - Review workflows
- `audit_areas` - Audit classification
- `working_papers` - Working papers
- `controls` - Controls
- `risks` - Risk assessment
- `evidence` - Evidence chain
- `templates` - Templates
- `rules` - Rule engine
- `billing` - Billing records
- `notices` - Notice management
- `compliance_calendar` - Compliance tracking

## Testing

### Test Registration & Login

1. Visit `http://localhost:3000`
2. Click "Register"
3. Fill registration form
4. Login with credentials

### Test Client Creation

1. Login to dashboard
2. Navigate to Clients
3. Click "Add Client"
4. Fill form and submit

### Test AI Features

API endpoints available at `http://localhost:8000/docs`

## Production Deployment

### Backend (Railway/Render)

```bash
git push
```

### Frontend (Vercel)

```bash
npm run build
npm run start
```

## Common Issues

### Database Connection Error

Ensure PostgreSQL is running and `.env` has correct credentials

### Port Already in Use

Change port in config or kill existing process

### CORS Errors

Ensure `NEXT_PUBLIC_API_URL` matches backend URL

## Support

For issues or questions, create an issue on GitHub.
