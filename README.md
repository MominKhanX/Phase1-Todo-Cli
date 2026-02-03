# Todo Evolution - Multi-User Web Application

A full-stack todo application with JWT authentication, built for hackathon demonstration.

## Phase II - Multi-User Web Application

**Features:**
- User registration and JWT authentication
- Personal task management (CRUD operations)
- User data isolation (security-first design)
- Responsive design (mobile 375px to desktop 1920px)
- Real-time visual feedback with toast notifications

**Tech Stack:**
- **Frontend**: Next.js 15+, React 19, TypeScript, Tailwind CSS
- **Backend**: FastAPI, SQLModel, Python 3.13+
- **Database**: Neon Serverless PostgreSQL
- **Auth**: JWT tokens (7-day expiry)
- **Deployment**: Vercel (frontend), Railway (backend)

## Quick Start

### Prerequisites

- Node.js 18+ (for frontend)
- Python 3.13+ (for backend)
- Neon account (free tier) for PostgreSQL
- Vercel account (free tier) for frontend deployment
- Railway account (free tier) for backend deployment

### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your DATABASE_URL and BETTER_AUTH_SECRET

# Start development server
uvicorn main:app --reload --port 8000
```

API docs available at: http://localhost:8000/docs

### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Configure environment
cp .env.example .env.local
# Edit .env.local with your NEXT_PUBLIC_API_URL

# Start development server
npm run dev
```

Frontend available at: http://localhost:3000

## Environment Variables

### Backend (.env)

```env
DATABASE_URL=postgresql://user:pass@host.neon.tech/db?sslmode=require
BETTER_AUTH_SECRET=your-secret-key-minimum-32-characters
JWT_ALGORITHM=HS256
JWT_EXPIRATION_DAYS=7
FRONTEND_URL=http://localhost:3000
```

### Frontend (.env.local)

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
BETTER_AUTH_SECRET=your-secret-key-minimum-32-characters
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /api/auth/register | Register new user |
| POST | /api/auth/login | Login and get JWT |
| GET | /api/{user_id}/tasks | List user's tasks |
| POST | /api/{user_id}/tasks | Create new task |
| GET | /api/{user_id}/tasks/{id} | Get single task |
| PUT | /api/{user_id}/tasks/{id} | Update task |
| DELETE | /api/{user_id}/tasks/{id} | Delete task |
| PATCH | /api/{user_id}/tasks/{id}/complete | Toggle completion |

See [OpenAPI spec](specs/1-multiuser-jwt-webapp/contracts/openapi.yaml) for full documentation.

## Deployment

### Deploy Backend to Railway

1. Create new project from GitHub
2. Select `backend` directory
3. Add environment variables:
   - `DATABASE_URL` (from Neon)
   - `BETTER_AUTH_SECRET`
   - `JWT_ALGORITHM=HS256`
   - `FRONTEND_URL` (Vercel URL after frontend deploy)
4. Deploy and copy URL

### Deploy Frontend to Vercel

1. Import GitHub repository
2. Set root directory to `frontend`
3. Add environment variables:
   - `NEXT_PUBLIC_API_URL` (Railway URL)
   - `BETTER_AUTH_SECRET`
4. Deploy and copy URL
5. Update Railway `FRONTEND_URL` with Vercel URL

## Project Structure

```
hackathon-todo-evolution/
├── backend/                 # FastAPI backend
│   ├── main.py             # App entry point
│   ├── models.py           # SQLModel database models
│   ├── routes/             # API route handlers
│   ├── auth.py             # JWT utilities
│   └── requirements.txt    # Python dependencies
├── frontend/               # Next.js frontend
│   ├── app/               # App Router pages
│   ├── components/        # React components
│   ├── hooks/             # Custom React hooks
│   ├── lib/               # Utilities and API client
│   └── package.json       # Node dependencies
├── specs/                  # Feature specifications
│   └── 1-multiuser-jwt-webapp/
│       ├── spec.md        # Requirements
│       ├── plan.md        # Architecture
│       ├── tasks.md       # Implementation tasks
│       └── contracts/     # API contracts
└── README.md              # This file
```

---

## Phase I - CLI Edition (Legacy)

The original command-line todo application is still available in the `src/` directory.

### Phase I Features

- **5 CRUD Operations**: Add, View, Update, Mark Complete, Delete tasks
- **Rich Terminal UI**: Beautiful tables, colors, emojis, and panels
- **Interactive Menu**: Simple numbered menu for all operations
- **In-Memory Storage**: Fast, lightweight (data resets on exit)
- **Type-Safe**: Full Python 3.13+ type hints and PEP 8 compliance

## Screenshots

```
╭─────────────────────────────────────╮
│  ✨ Polished CLI Todo - Phase I ✨  │
╰─────────────────────────────────────╯

Main Menu:
  [1] View all tasks
  [2] Add new task
  [3] Mark task complete
  [4] Update task
  [5] Delete task
  [6] Exit
```

## Requirements

- **Python**: 3.13 or higher
- **Package Manager**: UV (recommended) or pip
- **Terminal**: Windows Terminal, iTerm2, Terminal.app, or any modern terminal with color support

## Installation

### Option 1: Using UV (Recommended)

```bash
# Install UV if not already installed
curl -LsSf https://astral.sh/uv/install.sh | sh

# Clone or navigate to project directory
cd hackathon-todo-evolution

# Install dependencies
uv sync
```

### Option 2: Using pip

```bash
# Navigate to project directory
cd hackathon-todo-evolution

# Install dependencies
pip install -r requirements.txt
# OR install Rich directly
pip install rich>=13.7.0
```

## Usage

### Running the Application

```bash
# With UV
uv run python src/main.py

# With standard Python
python src/main.py
```

### Quick Start Guide

1. **View Tasks** - Select option `[1]` to see all tasks in a beautiful table
2. **Add Task** - Select option `[2]`, enter title and optional description
3. **Mark Complete** - Select option `[3]`, enter task ID to toggle completion
4. **Update Task** - Select option `[4]`, enter task ID and new values
5. **Delete Task** - Select option `[5]`, enter task ID and confirm deletion
6. **Exit** - Select option `[6]` to exit gracefully

### Example Workflow

```bash
$ python src/main.py

╭─────────────────────────────────────╮
│  ✨ Polished CLI Todo - Phase I ✨  │
╰─────────────────────────────────────╯

Main Menu:
  [1] View all tasks
  [2] Add new task
  [3] Mark task complete
  [4] Update task
  [5] Delete task
  [6] Exit

Choice: 2

➕ Add New Task
Task title: Buy groceries
Description (optional): Milk, eggs, bread
✓ Task added successfully! (ID: 1)

Choice: 1

📋 View All Tasks
┏━━━━┳━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━┳━━━━━━━━┳━━━━━━━━━━━━━━━━━┓
┃ ID ┃ Title         ┃ Description     ┃ Status ┃ Created         ┃
┡━━━━╇━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━╇━━━━━━━━╇━━━━━━━━━━━━━━━━━┩
│  1 │ Buy groceries │ Milk, eggs, ... │ ○      │ 2025-01-01 ...  │
└────┴───────────────┴─────────────────┴────────┴─────────────────┘

Choice: 3

✅ Mark Task Complete
Task ID: 1
✓ Task marked as completed!

Choice: 6
ℹ Goodbye! 👋
```

## Project Structure

```
hackathon-todo-evolution/
├── src/
│   ├── main.py         # Main entry point and menu loop
│   ├── models.py       # Task data model
│   ├── storage.py      # In-memory storage layer
│   ├── operations.py   # Business logic (CRUD operations)
│   └── ui.py          # Rich UI components
├── specs/              # Feature specifications
├── pyproject.toml     # Project configuration
├── .gitignore         # Git ignore patterns
└── README.md          # This file
```

## Architecture

The application follows a layered architecture:

1. **Domain Model** (`models.py`) - Task entity with validation
2. **Storage Layer** (`storage.py`) - In-memory list with ID generation
3. **Business Logic** (`operations.py`) - CRUD operations with validation
4. **Presentation Layer** (`ui.py`) - Rich terminal UI components
5. **Entry Point** (`main.py`) - Main menu loop and workflow orchestration

## Development

### Code Quality

All code follows:
- **PEP 8** style guidelines (79 character line length)
- **Type hints** for all function signatures
- **Docstrings** with examples for all public functions
- **Modular design** with clear separation of concerns

### Running Linters

```bash
# Format code
uv run ruff format src/

# Check linting
uv run ruff check src/

# Type checking
uv run mypy src/
```

## Limitations (Phase I)

- **No Persistence**: All tasks are stored in-memory and lost on exit
- **No Search/Filter**: View shows all tasks only
- **No Categories/Tags**: Tasks have title and description only
- **No Due Dates**: No scheduling or reminder features
- **No Multi-User**: Single-user, local-only application

These limitations are intentional for Phase I and will be addressed in future phases.

## Troubleshooting

### Rich not displaying colors

**Problem**: Terminal shows plain text without colors

**Solution**: Ensure you're using a modern terminal with color support:
- Windows: Use Windows Terminal (not CMD)
- macOS: Use iTerm2 or Terminal.app
- Linux: Use GNOME Terminal, Konsole, or similar

### Module not found errors

**Problem**: `ModuleNotFoundError: No module named 'rich'`

**Solution**: Install dependencies:
```bash
uv sync
# OR
pip install rich>=13.7.0
```

### Import errors between modules

**Problem**: `ModuleNotFoundError: No module named 'models'`

**Solution**: Run from project root directory:
```bash
# Make sure you're in: hackathon-todo-evolution/
python src/main.py
```

## License

MIT License - see project documentation for details.

## Credits

Built with:
- [Python 3.13+](https://www.python.org/)
- [Rich](https://github.com/Textualize/rich) - Beautiful terminal formatting
- [UV](https://github.com/astral-sh/uv) - Fast Python package manager

---

**Phase I - Polished CLI Edition** | Built for Hackathon Demo
