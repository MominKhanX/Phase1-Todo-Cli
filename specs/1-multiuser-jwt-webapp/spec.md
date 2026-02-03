# Feature Specification: Multi-User Todo Web Application with JWT Authentication

**Feature Branch**: `1-multiuser-jwt-webapp`
**Created**: 2026-01-06
**Status**: Draft
**Input**: User description: "Todo Full-Stack Web Application - Phase II (Multi-User with JWT Auth)"

## Overview

Transform the Phase I console todo application into a secure, modern, multi-user web application with persistent PostgreSQL database storage and JWT authentication. This feature enables multiple users to manage their personal task lists through a responsive web interface while ensuring strict data isolation between users.

**Target Audience**: Hackathon judges evaluating full-stack development, REST API design, authentication security, database persistence, and monorepo architecture.

**Core Value Proposition**: Five basic CRUD operations via secure REST API with JWT authentication, strict user data isolation, and responsive web UI.

## Clarifications

### Session 2026-01-06

- Q: What level of logging/observability is required for the application? → A: Basic request logging - log API requests (method, path, status code, duration) to console/stdout
- Q: What is the default display order for tasks in the list? → A: Newest first - tasks ordered by creation date descending (most recent at top)

## User Scenarios & Testing *(mandatory)*

### User Story 1 - User Registration (Priority: P1)

A new user visits the application and creates an account by providing their email, password, and name. Upon successful registration, they receive confirmation and can proceed to log in.

**Why this priority**: User registration is the gateway to the entire application. Without it, no other features can be accessed. This is the foundation of the multi-user system.

**Independent Test**: Can be fully tested by submitting the registration form with valid data and verifying the user account is created in the database. Delivers immediate value as users can establish their identity.

**Acceptance Scenarios**:

1. **Given** a visitor on the landing page, **When** they fill in email, password (min 8 chars), and name, and submit, **Then** the account is created and a success message is displayed
2. **Given** a visitor attempting registration, **When** they submit an email already in use, **Then** a clear error message indicates the email is taken (HTTP 400)
3. **Given** a visitor attempting registration, **When** they submit an invalid email format, **Then** a validation error is displayed immediately
4. **Given** a visitor attempting registration, **When** they leave required fields empty, **Then** the submit button remains disabled and field errors are shown

---

### User Story 2 - User Login (Priority: P1)

A registered user logs in with their email and password. Upon successful authentication, they receive a JWT token and are redirected to their personal dashboard.

**Why this priority**: Login is the access control mechanism. Combined with registration, it completes the authentication flow required for all protected features.

**Independent Test**: Can be fully tested by logging in with valid credentials and verifying the JWT token is returned and stored. Delivers value as users gain access to their protected resources.

**Acceptance Scenarios**:

1. **Given** a registered user on the login page, **When** they enter correct email and password, **Then** a JWT token is issued and they are redirected to the dashboard
2. **Given** a user attempting login, **When** they enter incorrect password, **Then** an "Invalid credentials" error is shown (HTTP 401)
3. **Given** a user attempting login, **When** they enter non-existent email, **Then** an "Invalid credentials" error is shown (same message for security)
4. **Given** a logged-in user, **When** they refresh the page, **Then** their session persists via stored JWT token

---

### User Story 3 - Add Task (Priority: P1)

An authenticated user creates a new task by entering a title and optional description. The task is saved to the database and appears in their task list.

**Why this priority**: This is the primary feature of a todo application. Users must be able to create tasks to derive any value from the system.

**Independent Test**: Can be fully tested by logging in, creating a task, and verifying it appears in the task list. Delivers core todo functionality value.

**Acceptance Scenarios**:

1. **Given** an authenticated user on the dashboard, **When** they click "Add Task", fill in title, and submit, **Then** the task is created with status "pending" and appears in the list
2. **Given** an authenticated user adding a task, **When** they include an optional description, **Then** the description is saved and displayed with the task
3. **Given** an authenticated user, **When** they submit a task with empty title, **Then** validation prevents submission and shows an error
4. **Given** an authenticated user, **When** they submit a task with title over 200 characters, **Then** validation prevents submission
5. **Given** an authenticated user, **When** the task is created, **Then** the task is associated with their user_id and only visible to them

---

### User Story 4 - View Tasks (Priority: P1)

An authenticated user views their list of tasks on the dashboard. The list shows task titles, descriptions (truncated), completion status, and creation dates, ordered by newest first.

**Why this priority**: Viewing tasks is essential for users to understand what they need to do. Without this, the add task feature has no visible outcome.

**Independent Test**: Can be fully tested by logging in and viewing the task list. Shows all user's tasks with relevant information.

**Acceptance Scenarios**:

1. **Given** an authenticated user with tasks, **When** they visit the dashboard, **Then** all their tasks are displayed with title, status icon, and date
2. **Given** an authenticated user with no tasks, **When** they visit the dashboard, **Then** a "No tasks yet" empty state message is shown
3. **Given** an authenticated user, **When** viewing tasks, **Then** long descriptions are truncated with "..." and can be expanded
4. **Given** an authenticated user, **When** tasks load, **Then** a loading skeleton is shown during fetch
5. **Given** an authenticated user with multiple tasks, **When** they view the task list, **Then** tasks are ordered by creation date descending (newest first)

---

### User Story 5 - Mark Task Complete/Incomplete (Priority: P2)

An authenticated user toggles a task's completion status by clicking a checkbox or toggle. The change is instantly reflected visually and persisted to the database.

**Why this priority**: Marking tasks complete is the core workflow of task management, but comes after basic CRUD as it modifies existing tasks.

**Independent Test**: Can be fully tested by clicking the completion toggle on an existing task and verifying the status updates both visually and in the database.

**Acceptance Scenarios**:

1. **Given** an authenticated user with a pending task, **When** they click the completion toggle, **Then** the task is marked complete with visual feedback (strikethrough, icon change)
2. **Given** an authenticated user with a completed task, **When** they click the completion toggle, **Then** the task is marked pending again
3. **Given** an authenticated user, **When** they toggle completion, **Then** the change is persisted and survives page refresh

---

### User Story 6 - Update Task (Priority: P2)

An authenticated user edits an existing task's title and/or description. Changes are saved and the updated task is displayed.

**Why this priority**: Editing allows users to fix mistakes or update task details, enhancing usability after core CRUD is established.

**Independent Test**: Can be fully tested by clicking edit on an existing task, modifying fields, and verifying changes persist.

**Acceptance Scenarios**:

1. **Given** an authenticated user viewing a task, **When** they click the edit button, **Then** an edit form appears with current values pre-filled
2. **Given** an authenticated user editing a task, **When** they change the title and save, **Then** the updated title is displayed
3. **Given** an authenticated user editing a task, **When** they change the description and save, **Then** the updated description is displayed
4. **Given** an authenticated user editing a task, **When** they submit invalid data (empty title, title > 200 chars), **Then** validation errors are shown

---

### User Story 7 - Delete Task (Priority: P2)

An authenticated user deletes a task. A confirmation dialog prevents accidental deletion. Upon confirmation, the task is permanently removed.

**Why this priority**: Deletion completes the CRUD operations and allows users to clean up their task list.

**Independent Test**: Can be fully tested by clicking delete, confirming, and verifying the task no longer appears in the list or database.

**Acceptance Scenarios**:

1. **Given** an authenticated user viewing a task, **When** they click delete, **Then** a confirmation dialog appears
2. **Given** a user in the delete confirmation dialog, **When** they confirm, **Then** the task is permanently deleted and removed from the list
3. **Given** a user in the delete confirmation dialog, **When** they cancel, **Then** the task remains unchanged
4. **Given** a deleted task, **When** the user refreshes, **Then** the task does not reappear (deletion persisted)

---

### User Story 8 - User Logout (Priority: P2)

An authenticated user logs out of the application. Their JWT token is cleared and they are redirected to the landing page.

**Why this priority**: Logout completes the authentication lifecycle and is essential for security, especially on shared devices.

**Independent Test**: Can be fully tested by clicking logout and verifying token is cleared and user cannot access protected pages.

**Acceptance Scenarios**:

1. **Given** an authenticated user, **When** they click the logout button, **Then** the JWT token is cleared from storage and they are redirected to landing page
2. **Given** a logged-out user, **When** they try to access the dashboard URL directly, **Then** they are redirected to the login page

---

### User Story 9 - User Data Isolation (Priority: P1 - CRITICAL)

Each user can only see, create, modify, and delete their own tasks. No user can access another user's data through any means, including URL manipulation.

**Why this priority**: This is a CRITICAL security requirement. Data isolation failure would be a severe vulnerability. Must be verified at multiple levels.

**Independent Test**: Can be fully tested by creating two user accounts, adding tasks to each, and verifying that neither user can see or modify the other's tasks even when attempting URL manipulation.

**Acceptance Scenarios**:

1. **Given** User A is logged in, **When** they view tasks, **Then** only User A's tasks are displayed (database queries filtered by user_id)
2. **Given** User A is logged in, **When** they try to access `/api/userB_id/tasks`, **Then** HTTP 403 Forbidden is returned
3. **Given** User A is logged in, **When** they try to modify User B's task via API, **Then** HTTP 403 Forbidden is returned
4. **Given** User A is logged in, **When** they try to delete User B's task via API, **Then** HTTP 403 Forbidden is returned
5. **Given** any API request, **When** no JWT token is provided, **Then** HTTP 401 Unauthorized is returned
6. **Given** any API request, **When** an invalid/expired JWT token is provided, **Then** HTTP 401 Unauthorized is returned

---

### User Story 10 - Responsive Design (Priority: P3)

The application works on mobile devices (375px width) and desktop (1920px width) with appropriate layouts for each.

**Why this priority**: While important for accessibility, responsive design is an enhancement after core functionality works.

**Independent Test**: Can be fully tested by accessing the application at different viewport sizes and verifying usability.

**Acceptance Scenarios**:

1. **Given** a user on mobile (375px), **When** they use the app, **Then** tasks stack vertically and touch targets are at least 44x44px
2. **Given** a user on desktop (1920px), **When** they use the app, **Then** tasks display in a grid or wider layout
3. **Given** a user on tablet (768px), **When** they use the app, **Then** the layout adapts appropriately

---

### Edge Cases

- What happens when the database connection fails? System displays a user-friendly error message (HTTP 500 with `{ detail: "Service temporarily unavailable" }`)
- What happens when the user's session expires mid-task? System shows re-login message and redirects to login page
- What happens when network times out? Frontend shows error message with retry option
- What happens when user submits special characters in title/description? Characters are properly escaped and stored/displayed correctly
- What happens during concurrent task updates? Last write wins - most recent update is persisted
- What happens when user creates 50+ tasks? System handles without performance degradation

## Requirements *(mandatory)*

### Functional Requirements

**Authentication**
- **FR-001**: System MUST allow new users to register with email, password, and name
- **FR-002**: System MUST validate email format (Pydantic EmailStr) and uniqueness
- **FR-003**: System MUST hash passwords using bcrypt with cost factor 12 before storage
- **FR-004**: System MUST never store plaintext passwords
- **FR-005**: System MUST never return password hashes in API responses
- **FR-006**: System MUST allow registered users to log in with email and password
- **FR-007**: System MUST issue JWT tokens on successful login with 7-day expiration
- **FR-008**: System MUST verify JWT token signature on all protected API endpoints
- **FR-009**: System MUST return 401 Unauthorized for missing, invalid, or expired tokens
- **FR-010**: System MUST compare token user_id with URL path user_id and return 403 if mismatch
- **FR-011**: Users MUST be able to log out (client-side token deletion)

**Task Management**
- **FR-012**: System MUST allow authenticated users to create tasks with title (required, 1-200 chars) and description (optional, max 1000 chars)
- **FR-013**: System MUST set task.user_id to the authenticated user's ID on creation
- **FR-014**: System MUST filter all task queries by authenticated user_id (WHERE user_id = token_user_id)
- **FR-015**: Users MUST be able to view all their tasks (list endpoint)
- **FR-015a**: Task list MUST be ordered by creation date descending (newest first)
- **FR-016**: Users MUST be able to view a single task's details
- **FR-017**: Users MUST be able to update task title and/or description
- **FR-018**: Users MUST be able to toggle task completion status
- **FR-019**: Users MUST be able to delete their own tasks
- **FR-020**: System MUST verify task ownership before any modification or deletion

**Data Persistence**
- **FR-021**: System MUST persist all user and task data to PostgreSQL database
- **FR-022**: Data MUST survive backend restarts
- **FR-023**: System MUST cascade delete user's tasks when user is deleted

**User Interface**
- **FR-024**: Landing page MUST provide signup and login forms with toggle between views
- **FR-025**: Dashboard MUST be protected (redirect to login if not authenticated)
- **FR-026**: Dashboard MUST display user's name and logout button
- **FR-027**: Dashboard MUST show loading state during data fetch
- **FR-028**: Dashboard MUST show "No tasks yet" message when task list is empty
- **FR-029**: Task form MUST validate input in real-time
- **FR-030**: Delete action MUST show confirmation dialog before proceeding
- **FR-031**: UI MUST be responsive for mobile (375px) and desktop (1920px)

**Error Handling**
- **FR-032**: System MUST return appropriate HTTP status codes (200, 201, 400, 401, 403, 404, 500)
- **FR-033**: All errors MUST return JSON format: `{ detail: "error message" }`
- **FR-034**: Frontend MUST display user-friendly error messages

### Key Entities

- **User**: Represents a registered user of the system. Key attributes: unique identifier, email address (unique, lowercase), display name, hashed password, account creation timestamp. Users own zero or more tasks.

- **Task**: Represents a todo item belonging to a user. Key attributes: unique identifier, owner (user), title (required), description (optional), completion status (boolean), creation timestamp, last update timestamp. Tasks belong to exactly one user.

## Success Criteria *(mandatory)*

### Measurable Outcomes

**Authentication & Security**
- **SC-001**: Users can complete signup in under 30 seconds
- **SC-002**: Users can log in and reach dashboard in under 10 seconds
- **SC-003**: 100% of API requests without valid JWT return 401 Unauthorized
- **SC-004**: 100% of cross-user access attempts return 403 Forbidden
- **SC-005**: Password hashes never appear in any API response (0 occurrences verified)

**Task Management**
- **SC-006**: Users can add a task in under 15 seconds
- **SC-007**: Users can mark a task complete with a single click (< 2 seconds response)
- **SC-008**: Users can update a task in under 20 seconds
- **SC-009**: Users can delete a task in under 10 seconds (including confirmation)
- **SC-010**: Task list loads within 2 seconds for up to 50 tasks

**Data Persistence**
- **SC-011**: Data survives backend restart (100% retention verified)
- **SC-012**: User can log out and log back in with all tasks intact

**Responsive Design**
- **SC-013**: All interactive elements are usable on 375px viewport
- **SC-014**: Touch targets meet minimum 44x44px on mobile
- **SC-015**: Layout adapts appropriately between mobile, tablet, and desktop

**Deployment**
- **SC-016**: Frontend accessible via public HTTPS URL
- **SC-017**: Backend accessible via public HTTPS URL
- **SC-018**: Demo video completed in under 90 seconds showing all features

## Scope & Boundaries

### In Scope
- User registration and login with JWT authentication
- CRUD operations for personal tasks (Add, View, Update, Delete, Mark Complete)
- Responsive web UI (mobile and desktop)
- PostgreSQL database persistence
- Secure API with user data isolation
- Deployment to cloud platforms (Vercel for frontend, Railway/Render for backend)

### Out of Scope (Explicitly Excluded)
- Phase I console application changes (remains intact in /src folder)
- AI chatbot integration (Phase III)
- Natural language task commands (Phase III)
- Advanced task features: priorities, tags, due dates, recurring tasks (Phase V)
- Real-time sync, WebSockets, Server-Sent Events (Phase V)
- Email/push notifications (Phase V)
- Docker/Kubernetes deployment (Phase IV)
- CI/CD pipelines (Phase IV)
- Multiple task lists per user
- Task sharing between users
- File attachments on tasks
- Password reset/forgot password flow (nice-to-have for future)

## Assumptions

1. Users have a modern web browser (Chrome, Firefox, Safari, Edge - latest 2 versions)
2. Users have a stable internet connection
3. Email addresses serve as unique identifiers (no username system)
4. All timestamps use UTC
5. English is the only supported language
6. Neon Serverless PostgreSQL free tier is sufficient for hackathon demo load
7. Vercel and Railway/Render free tiers are sufficient for deployment
8. JWT secret (BETTER_AUTH_SECRET) will be at least 32 characters
9. Password minimum length is 8 characters (industry standard)
10. Session expires after 7 days (reasonable for demo purposes)

## Dependencies

- Neon Serverless PostgreSQL (cloud database provider)
- Vercel (frontend hosting)
- Railway or Render (backend hosting)
- Better Auth library (frontend JWT handling)
- python-jose library (backend JWT verification)
- passlib with bcrypt (password hashing)

## Non-Functional Considerations

### Performance
- API response times under 500ms for typical operations
- Frontend initial load under 3 seconds on 3G connection
- Support for 10+ concurrent users (hackathon demo scale)

### Security
- All data in transit encrypted via HTTPS
- Passwords hashed with bcrypt (cost factor 12)
- JWT tokens signed with shared secret
- CORS configured to allow only frontend domain
- No sensitive data logged (passwords, tokens)

### Availability
- Deployed on managed platforms with automatic scaling
- Database backups handled by Neon

### Observability
- Basic request logging to console/stdout for each API request
- Log format includes: HTTP method, path, response status code, duration (ms)
- No PII (passwords, tokens) in logs
- Logs aid debugging during hackathon demo and judging
