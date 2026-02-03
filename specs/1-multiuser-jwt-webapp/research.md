# Research: Multi-User Todo Web Application with JWT Authentication

**Feature Branch**: `1-multiuser-jwt-webapp`
**Date**: 2026-01-06
**Status**: Complete

## Technology Decisions

### 1. Frontend Framework

**Decision**: Next.js 16+ with App Router

**Rationale**:
- Hackathon requirement explicitly specifies "Next.js 16+ with App Router"
- App Router provides Server Components by default for better performance
- Built-in routing eliminates need for external router library
- Excellent TypeScript support out of the box
- Native Vercel deployment integration

**Alternatives Considered**:
- Pages Router: Older pattern, simpler but not future-proof, fewer performance optimizations
- Create React App: No SSR, deprecated by React team, missing built-in routing
- Vite + React: Fast dev server but requires manual SSR setup, no built-in routing

### 2. Authentication Library

**Decision**: Better Auth with JWT tokens

**Rationale**:
- Hackathon requirement specifies "Better Auth"
- JWT-first design aligns with stateless architecture requirement
- TypeScript-native with excellent type safety
- Lightweight compared to feature-heavy alternatives
- Shared secret (BETTER_AUTH_SECRET) enables backend verification

**Alternatives Considered**:
- NextAuth.js: More popular but session-focused, heavier weight
- Custom JWT implementation: Full control but more development time
- Auth0/Firebase Auth: External dependency, overkill for hackathon scope

### 3. Backend Framework

**Decision**: Python FastAPI with async/await

**Rationale**:
- Hackathon requirement specifies "Python 3.13+ with FastAPI"
- Async support for non-blocking I/O operations
- Built-in OpenAPI documentation (/docs endpoint)
- Pydantic integration for request/response validation
- Dependency injection system simplifies testing and auth

**Alternatives Considered**:
- Flask: Simpler but synchronous, less modern
- Django REST Framework: More batteries-included but heavier
- Express.js: Would require different language stack

### 4. ORM/Database Access

**Decision**: SQLModel (SQLAlchemy + Pydantic)

**Rationale**:
- Hackathon requirement specifies "SQLModel"
- Combines ORM functionality with Pydantic validation
- Native FastAPI integration
- Single model serves as both database schema and API schema
- Automatic JSON serialization

**Alternatives Considered**:
- Raw SQLAlchemy: More powerful but more boilerplate
- Raw SQL with psycopg2: Full control but error-prone, no ORM benefits
- Tortoise ORM: Async-first but less mature ecosystem

### 5. Database

**Decision**: Neon Serverless PostgreSQL

**Rationale**:
- Hackathon requirement specifies "Neon Serverless PostgreSQL"
- No local PostgreSQL installation required
- Generous free tier (3 GB storage, 1 compute unit)
- Auto-scaling and auto-suspend for cost optimization
- Standard PostgreSQL compatibility

**Alternatives Considered**:
- Supabase: Good alternative but includes more features than needed
- Local PostgreSQL: Complicates development setup and deployment
- PlanetScale/MySQL: Different SQL dialect, less PostgreSQL ecosystem

### 6. JWT Token Storage

**Decision**: localStorage

**Rationale**:
- Simplest implementation for hackathon timeline
- Persists across browser tabs and sessions
- Standard practice for JWT client-side storage
- Easy to implement with Axios interceptors

**Alternatives Considered**:
- sessionStorage: More secure but cleared on tab close (worse UX)
- httpOnly cookies: Most secure but requires backend cookie handling
- Memory only: Doesn't persist, requires re-login on refresh

**Security Note**: localStorage is vulnerable to XSS attacks. For production, httpOnly cookies are recommended. Acceptable for hackathon demo scope.

### 7. HTTP Client

**Decision**: Axios

**Rationale**:
- Request/response interceptors simplify JWT header injection
- Clean API for making HTTP requests
- Automatic JSON parsing
- Better error handling than native fetch

**Alternatives Considered**:
- Native fetch: No dependencies but manual interceptor logic required
- tRPC: Type-safe but requires full-stack TypeScript, overkill for scope
- SWR/React Query: Data fetching libraries, orthogonal to HTTP client choice

### 8. State Management

**Decision**: React hooks (useState, useEffect)

**Rationale**:
- Built-in, no additional dependencies
- Sufficient for Phase II scope (single page with task list)
- Simpler mental model than external libraries
- Easy to upgrade later if needed

**Alternatives Considered**:
- Zustand: Minimal and clean but unnecessary for current scope
- Redux: Powerful but overkill, significant boilerplate
- Jotai/Recoil: Atomic state but adds complexity without benefit

### 9. Styling

**Decision**: Tailwind CSS

**Rationale**:
- Hackathon requirement specifies "Tailwind CSS"
- Utility-first approach enables rapid prototyping
- No context switching between files
- Built-in responsive design utilities
- Excellent documentation

**Alternatives Considered**:
- CSS Modules: Scoped but slower iteration
- Styled Components: CSS-in-JS with runtime overhead
- Plain CSS: No constraints but harder to maintain consistency

### 10. Backend Deployment

**Decision**: Railway (with Render as backup)

**Rationale**:
- Generous free tier (500 hours/month)
- Simple GitHub integration for auto-deploy
- Environment variable management
- No credit card required for free tier
- Good documentation

**Alternatives Considered**:
- Render: Equally good, slightly slower cold starts
- Heroku: Requires credit card even for free tier
- Fly.io: More complex setup for simple use case

### 11. Frontend Deployment

**Decision**: Vercel

**Rationale**:
- Default platform for Next.js (same company)
- Zero-configuration deployment
- Automatic HTTPS
- Edge network for fast loading
- Generous free tier

**Alternatives Considered**:
- Netlify: Good alternative but less Next.js optimization
- Cloudflare Pages: Newer, less mature Next.js support
- Self-hosted: Unnecessary complexity

### 12. Error Handling Pattern

**Decision**: FastAPI HTTPException with JSON responses

**Rationale**:
- Built-in FastAPI pattern
- Consistent error response format: `{ detail: "message" }`
- Automatic status code handling
- Easy to customize with exception handlers

**Alternatives Considered**:
- Custom exception classes: More structured but more code
- String returns with status codes: Non-standard, harder to parse

## Best Practices Identified

### JWT Authentication Flow
1. User submits credentials to `/api/auth/login`
2. Backend verifies credentials, generates JWT with user_id in payload
3. Frontend stores JWT in localStorage
4. Axios interceptor adds `Authorization: Bearer <token>` to all requests
5. Backend middleware extracts and verifies token on protected routes
6. user_id from token used for database filtering

### User Data Isolation Pattern
1. Extract user_id from verified JWT token (never from URL alone)
2. Compare token user_id with URL path user_id parameter
3. Return 403 Forbidden if mismatch
4. All database queries include `WHERE user_id = token_user_id`
5. Never trust frontend for authorization decisions

### API Design Patterns
1. RESTful resource naming: `/api/{user_id}/tasks`
2. Consistent HTTP methods: GET (read), POST (create), PUT (update), DELETE (remove), PATCH (partial update)
3. Standard status codes: 200, 201, 400, 401, 403, 404, 500
4. JSON request/response bodies
5. Error format: `{ detail: "error message" }`

### Database Schema Patterns
1. UUID or string IDs for users (Better Auth compatibility)
2. Auto-increment integers for tasks (simple, sequential)
3. Foreign key with CASCADE DELETE for referential integrity
4. Timestamps on all records (created_at, updated_at)
5. Indexes on frequently queried columns (user_id, email)

### Frontend Architecture Patterns
1. Server Components by default (no client-side JS until needed)
2. 'use client' directive only for interactive components
3. API client in `/lib/api.ts` with centralized configuration
4. Custom hooks for data fetching (`useTasks`, `useAuth`)
5. Component composition: Page → Layout → Components

## Integration Patterns

### Frontend-Backend Communication
```
Next.js Page (Server Component)
    ↓ (initial data load)
Client Component ('use client')
    ↓ (user interaction)
Axios API Client (lib/api.ts)
    ↓ (JWT in Authorization header)
FastAPI Endpoint
    ↓ (JWT verification)
Business Logic
    ↓ (user_id filtering)
SQLModel Query
    ↓
Neon PostgreSQL
```

### Authentication State Flow
```
App Load → Check localStorage for JWT
    ├── JWT exists → Verify with backend → Dashboard
    └── No JWT → Landing Page → Login/Signup
        ↓
Login Success → Store JWT → Redirect to Dashboard
        ↓
Logout → Clear JWT → Redirect to Landing
```

## Resolved Clarifications

All technical context items are resolved. No NEEDS CLARIFICATION markers remain.

| Item | Resolution |
|------|------------|
| Language/Version | Python 3.13+ (backend), TypeScript 5+ (frontend) |
| Primary Dependencies | FastAPI, SQLModel, Next.js, Tailwind CSS, Better Auth, Axios |
| Storage | Neon Serverless PostgreSQL |
| Testing | Manual testing (hackathon scope) |
| Target Platform | Web (responsive: mobile 375px to desktop 1920px) |
| Project Type | Web application (monorepo: frontend + backend) |
| Performance Goals | API <500ms, Frontend load <3s, 10+ concurrent users |
| Constraints | JWT 7-day expiry, user isolation enforced |
| Scale/Scope | Hackathon demo (10-50 users, 50+ tasks per user) |
