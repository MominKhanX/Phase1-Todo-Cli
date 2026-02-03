# Quickstart Guide: Multi-User Todo Web Application

**Feature Branch**: `1-multiuser-jwt-webapp`
**Date**: 2026-01-06

## Prerequisites

### Required Accounts
- [ ] GitHub account (for repository and deployment)
- [ ] Neon account (https://neon.tech) - Free tier
- [ ] Vercel account (https://vercel.com) - Free tier
- [ ] Railway account (https://railway.app) OR Render account (https://render.com) - Free tier

### Development Tools
- [ ] Node.js 18+ (for frontend)
- [ ] Python 3.13+ (for backend)
- [ ] Git (version control)
- [ ] Code editor (VS Code recommended)

## Project Setup

### 1. Clone Repository

```bash
git clone https://github.com/your-username/hackathon-todo-evolution.git
cd hackathon-todo-evolution
git checkout 1-multiuser-jwt-webapp
```

### 2. Set Up Neon Database

1. Go to https://neon.tech and sign up
2. Create a new project named "todo-evolution"
3. Copy the connection string (looks like `postgresql://user:pass@host/db`)
4. Save it for the backend `.env` file

### 3. Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env
# Edit .env with your values:
# DATABASE_URL=postgresql://...
# BETTER_AUTH_SECRET=your-secret-key-at-least-32-chars
# JWT_ALGORITHM=HS256

# Run database initialization (creates tables)
python -c "from database import init_db; init_db()"

# Start development server
uvicorn main:app --reload --port 8000
```

Backend will be available at http://localhost:8000
API docs at http://localhost:8000/docs

### 4. Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Create .env.local file
cp .env.example .env.local
# Edit .env.local with your values:
# NEXT_PUBLIC_API_URL=http://localhost:8000
# BETTER_AUTH_SECRET=same-secret-as-backend

# Start development server
npm run dev
```

Frontend will be available at http://localhost:3000

## Environment Variables

### Backend (.env)

```env
# Database (from Neon)
DATABASE_URL=postgresql://user:password@host.neon.tech/dbname?sslmode=require

# Authentication
BETTER_AUTH_SECRET=your-super-secret-key-minimum-32-characters
JWT_ALGORITHM=HS256
JWT_EXPIRATION_DAYS=7

# CORS (frontend URL)
FRONTEND_URL=http://localhost:3000
```

### Frontend (.env.local)

```env
# Backend API URL
NEXT_PUBLIC_API_URL=http://localhost:8000

# Authentication (must match backend)
BETTER_AUTH_SECRET=your-super-secret-key-minimum-32-characters
```

## Verification Steps

### 1. Test Backend

```bash
# Health check
curl http://localhost:8000/

# Register user
curl -X POST http://localhost:8000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"password123","name":"Test User"}'

# Login user
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"password123"}'
# Save the access_token from response

# Create task (replace TOKEN and USER_ID)
curl -X POST http://localhost:8000/api/{USER_ID}/tasks \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {TOKEN}" \
  -d '{"title":"Test task"}'
```

### 2. Test Frontend

1. Open http://localhost:3000
2. Click "Sign Up" and create account
3. Log in with credentials
4. Create a task
5. Verify task appears in list
6. Mark task complete
7. Delete task
8. Log out

### 3. Test Security

1. Create two user accounts (User A and User B)
2. Add tasks to each account
3. Log in as User A
4. Attempt to access User B's tasks via URL manipulation
5. Verify 403 Forbidden response
6. Verify User A only sees their own tasks

## Deployment

### Deploy Backend to Railway

1. Go to https://railway.app
2. Create new project from GitHub repo
3. Select the `backend` directory
4. Add environment variables:
   - `DATABASE_URL` (from Neon)
   - `BETTER_AUTH_SECRET`
   - `JWT_ALGORITHM=HS256`
   - `FRONTEND_URL` (your Vercel URL, add after frontend deploy)
5. Deploy and copy the generated URL

### Deploy Frontend to Vercel

1. Go to https://vercel.com
2. Import GitHub repository
3. Set root directory to `frontend`
4. Add environment variables:
   - `NEXT_PUBLIC_API_URL` (Railway URL from previous step)
   - `BETTER_AUTH_SECRET` (same as backend)
5. Deploy and copy the generated URL
6. Update Railway's `FRONTEND_URL` with Vercel URL

### Post-Deployment Verification

1. Access frontend via Vercel URL
2. Register new account
3. Perform all CRUD operations
4. Verify data persists after page refresh
5. Test on mobile device (responsive design)

## Common Issues

### CORS Errors

**Symptom**: "Access-Control-Allow-Origin" errors in browser console

**Solution**: Verify `FRONTEND_URL` in backend `.env` matches frontend domain exactly (including https://)

### JWT Token Errors

**Symptom**: 401 Unauthorized on all requests

**Solution**:
1. Verify `BETTER_AUTH_SECRET` is identical in frontend and backend
2. Check token is being stored in localStorage
3. Verify Axios interceptor is adding Authorization header

### Database Connection Errors

**Symptom**: 500 Internal Server Error on API calls

**Solution**:
1. Verify `DATABASE_URL` is correct
2. Ensure `?sslmode=require` is in connection string for Neon
3. Check Neon project is not suspended (wake up if needed)

### Tasks Not Appearing

**Symptom**: Tasks created but list is empty

**Solution**:
1. Check browser console for API errors
2. Verify user_id in localStorage matches API calls
3. Check database for tasks with correct user_id

## Development Commands

```bash
# Backend
cd backend
uvicorn main:app --reload            # Start dev server
pip freeze > requirements.txt        # Update dependencies

# Frontend
cd frontend
npm run dev                          # Start dev server
npm run build                        # Production build
npm run lint                         # Check code style

# Git
git status                           # Check changes
git add .                            # Stage all changes
git commit -m "feat: description"    # Commit
git push origin 1-multiuser-jwt-webapp  # Push to branch
```

## Next Steps

After completing this quickstart:

1. Run `/sp.tasks` to generate detailed implementation tasks
2. Run `/sp.implement` to generate code from specifications
3. Test all features manually
4. Record demo video (< 90 seconds)
5. Submit to hackathon
