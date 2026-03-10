## Agentic AI Interview Evaluation System

This is a full‑stack, AI‑driven interview evaluation platform built with:

- **Backend**: FastAPI (Python), PostgreSQL
- **Frontend**: React + TypeScript (Vite)
- **Auth**: JWT, role‑based access (admin vs candidate)
- **AI**: Pluggable LLM API integration for resume analysis, question generation, and evaluation summaries
- **Proctoring**: Browser webcam + mic, tab‑switch and camera‑off violation logging
- **Deployment**: Docker + docker‑compose

### High‑Level Features

- **Candidate flow**
  - Registration with resume upload.
  - AI‑extracted skills and tailored technical questions.
  - 30 technical + 30 aptitude + 5 speaking questions (65 total, unique and shuffled).
  - Adaptive difficulty for technical questions with weighted scoring.
  - Speaking section with timed microphone recordings per question.
  - Continuous webcam requirement, basic proctoring and violation logging.

- **Admin flow**
  - Admin authentication.
  - Candidate list and detailed reports.
  - Scores by section (technical, aptitude, speaking) and overall recommendation.
  - Proctoring violation history.
  - Downloadable PDF report.

### Quick Start (Docker)

1. **Create environment file**

   Create `.env` in the project root:

   ```bash
   touch .env
   ```

   Add (and customize) at least:

   ```bash
   POSTGRES_DB=ai_interview
   POSTGRES_USER=ai_interview_user
   POSTGRES_PASSWORD=change_me
   POSTGRES_HOST=db
   POSTGRES_PORT=5432

   JWT_SECRET=change_this_secret
   JWT_ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=120

   AI_API_KEY=your_llm_api_key_here
   AI_API_BASE_URL=https://api.openai.com/v1
   AI_MODEL_NAME=gpt-4.1-mini
   ```

2. **Build and run**

   From the project root:

   ```bash
   docker-compose up --build
   ```

   - Backend: `http://localhost:8000`
   - API docs: `http://localhost:8000/docs`
   - Frontend: `http://localhost:3000`

   Treat `http://localhost:3000` as your **production‑like link** when running via Docker.

3. **First admin user**

   For simplicity, the backend seeds a default admin on startup:

   - Email: `admin@example.com`
   - Password: `admin123`  (change via DB or future admin settings)

### Development (without Docker)

You can also run backend and frontend separately using local Python + Node.js. See the `backend/README.md` and `frontend/README.md` (to be generated) for details.

### Security Notes

- **Do not** commit `.env` or real API keys.
- Uploaded resumes are stored encrypted at rest.
- Audio recordings are stored under a dedicated media path with non‑guessable filenames.
- JWT tokens are used for stateless auth; HTTPS termination is expected at the reverse proxy or hosting provider in real production.

