# Frequently Asked Questions

## Installation

### Q: Do I need PostgreSQL installed?
A: Yes, PostgreSQL 14+ is required. Docker-Compose includes it.

### Q: Can I use SQLite instead of PostgreSQL?
A: For development only. Change `DATABASE_URL` to `sqlite:///./test.db`

### Q: How do I reset the database?
A: Delete the database and recreate:
```bash
dropdb caflow_db
creatdb caflow_db
```

## Usage

### Q: How do I add a new client?
A: Use the Clients page in dashboard or API:
```bash
POST /api/v1/clients
```

### Q: How do I generate a requirement list?
A: Create engagement, then use:
```bash
POST /api/v1/requirements/generate
```

### Q: Can I upload documents?
A: Yes, use the Documents page or API endpoint.

## Features

### Q: Are there AI features?
A: Yes! Agents for LR generation, document analysis, and ledger audit.

### Q: Can I customize templates?
A: Yes, in the Templates module.

### Q: Is multi-client support available?
A: Yes, manage unlimited clients.

## Deployment

### Q: Can I deploy to AWS?
A: Yes, use RDS for database, EC2 for backend, S3 for files.

### Q: What about Heroku?
A: Free tier deprecated, use Railway or Render.

### Q: Is SSL/HTTPS required?
A: Yes, for production deployment.

## Performance

### Q: How many concurrent users supported?
A: Scales to thousands with proper infrastructure.

### Q: How large can documents be?
A: Default 50MB, configurable in `.env`

### Q: Is caching implemented?
A: Basic caching, implement Redis for better performance.

## Security

### Q: Are passwords secure?
A: Yes, using bcrypt hashing.

### Q: Is data encrypted?
A: At rest: Database encryption. In transit: HTTPS/SSL.

### Q: Can I enable 2FA?
A: Framework supports it, needs implementation.

## Technical

### Q: Can I modify the API?
A: Yes, it's open source.

### Q: How do I add new fields to models?
A: Update model, create migration, deploy.

### Q: Can I use different database?
A: Possible, would need adapter implementation.

## Support

### Q: Where do I report bugs?
A: GitHub Issues

### Q: How do I suggest features?
A: GitHub Discussions or Issues

### Q: Is there paid support?
A: This is open source, community support only.

---

For more help, see QUICKSTART.md or GitHub Issues.
