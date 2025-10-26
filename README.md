# AI Mindmap Generator

AI-powered mindmap generation from text and PDF files.

## Project Structure

```
.
├── frontend/          # Next.js 14 + React 18 + TypeScript
├── backend/           # FastAPI + Python 3.11+
├── brainmap-creator.md       # PRD document
└── mindmap_backlog.csv       # Development backlog
```

## Prerequisites

- Node.js 18+ (for frontend)
- Python 3.11+ (for backend)
- Supabase account
- OpenAI API key
- Redis (optional for MVP, can use in-memory rate limiting)

## Backend Setup

### 1. Install Dependencies

```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate

pip install -r requirements.txt
```

### 2. Configure Environment

```bash
cp .env.example .env
# Edit .env with your credentials
```

### 3. Initialize Database

1. Go to your Supabase project dashboard
2. Navigate to SQL Editor
3. Run the SQL script in `backend/init_db.sql`

### 4. Run Backend

```bash
# From backend directory
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

API will be available at http://localhost:8000
API docs at http://localhost:8000/docs

## Frontend Setup

### 1. Install Dependencies

```bash
cd frontend
npm install
```

### 2. Configure Environment

```bash
# Create .env.local
echo "NEXT_PUBLIC_API_URL=http://localhost:8000" > .env.local
```

### 3. Run Frontend

```bash
npm run dev
```

Frontend will be available at http://localhost:3000

## Development Milestones

- [x] M1: Basic Infrastructure Setup
- [ ] M2: Core Generation (Text to Mindmap)
- [ ] M3: PDF Support
- [ ] M4: Complete User Experience
- [ ] M5: Production Deployment

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login
- `POST /api/auth/refresh` - Refresh access token

### Health
- `GET /health` - Health check
- `GET /ready` - Readiness check

## Tech Stack

### Frontend
- Next.js 14
- React 18
- TypeScript
- Tailwind CSS
- shadcn/ui
- react-flow (for mindmap rendering)

### Backend
- FastAPI
- Python 3.11+
- Supabase (PostgreSQL)
- OpenAI GPT-4
- Redis (rate limiting)
- PyMuPDF (PDF parsing)

## License

MIT
