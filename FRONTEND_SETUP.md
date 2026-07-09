# CAFlow Frontend Setup & Run Guide

## Prerequisites

- Node.js 18+
- npm or yarn

## Installation

### 1. Clone and setup

```bash
cd frontend
npm install
```

### 2. Configure environment

Create `.env.local` file:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### 3. Start development server

```bash
npm run dev
```

Frontend will run on `http://localhost:3000`

## Build for production

```bash
npm run build
npm run start
```

## Available pages

- `/` - Home page
- `/auth/login` - Login
- `/auth/register` - Register
- `/dashboard` - Main dashboard
- `/dashboard/clients` - Clients
- `/dashboard/engagements` - Engagements
- `/dashboard/documents` - Documents
- `/dashboard/tasks` - Tasks
- `/dashboard/queries` - Queries
- `/dashboard/reports` - Reports

## API Integration

All API calls go through `lib/api/client.ts` which includes:
- Base URL from `.env.local`
- Automatic token handling
- Error handling

## Component Structure

- `components/ui/` - Reusable UI components (Button, Input, etc.)
- `components/layout/` - Layout components (Sidebar, Navbar)
- `lib/api/` - API integration
- `lib/store/` - Zustand store for state management
