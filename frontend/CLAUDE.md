# Frontend Development Guide

## Project Structure

```
frontend/
├── app/
│   ├── layout.tsx        # Root layout with global styles
│   ├── page.tsx          # Landing page (login/signup toggle)
│   ├── signup/
│   │   └── page.tsx      # Dedicated signup page
│   └── dashboard/
│       ├── layout.tsx    # Protected dashboard layout
│       └── page.tsx      # Task list view
├── components/
│   ├── AuthForm.tsx      # Login/signup form
│   ├── Header.tsx        # Dashboard header with logout
│   ├── TaskList.tsx      # Task list container
│   ├── TaskItem.tsx      # Individual task display
│   └── TaskForm.tsx      # Add/edit task form
├── hooks/
│   ├── useAuth.ts        # Authentication state hook
│   └── useTasks.ts       # Task CRUD operations hook
├── lib/
│   ├── api.ts            # Axios client with JWT interceptor
│   ├── auth.ts           # Auth helper functions
│   └── types.ts          # TypeScript interfaces
├── package.json
├── tsconfig.json
├── next.config.js
├── tailwind.config.ts
├── postcss.config.js
└── .env.example
```

## Running Locally

```bash
cd frontend
npm install
cp .env.example .env.local  # Edit with your backend URL
npm run dev
```

Open http://localhost:3000

## Key Patterns

### Authentication Flow
1. User submits login/signup form
2. API returns JWT token and user_id
3. Store both in localStorage
4. Axios interceptor adds token to all requests
5. Protected routes check for token presence

### Protected Routes
Dashboard pages check for token on mount:
```tsx
const { isAuthenticated, loading } = useAuth();
if (loading) return <LoadingSpinner />;
if (!isAuthenticated) redirect('/');
```

### API Calls
All API calls use the configured Axios instance:
```tsx
import api from '@/lib/api';
const tasks = await api.get(`/${userId}/tasks`);
```

## Environment Variables

- `NEXT_PUBLIC_API_URL`: Backend API base URL
- `BETTER_AUTH_SECRET`: JWT secret (must match backend)

## Styling

Uses Tailwind CSS utility classes. Common patterns:
- `px-4 py-2`: Padding
- `rounded-lg`: Border radius
- `bg-blue-500 hover:bg-blue-600`: Colors with hover
- `flex items-center justify-between`: Flexbox alignment
