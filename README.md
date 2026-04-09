# 🚗 Sistem Manajemen Keuangan Rental Mobil

> Car Rental Financial Management System — Built with FastAPI + Streamlit + PostgreSQL

## 📋 Overview

Aplikasi pengelolaan keuangan untuk usaha rental mobil yang mencakup:
- ✅ Pencatatan transaksi pemasukan dan pengeluaran
- ✅ Pengelolaan data transaksi (CRUD + soft delete)
- ✅ Perhitungan otomatis pemasukan, pengeluaran, dan profit
- 📊 Visualisasi data keuangan (grafik)
- 📄 Laporan keuangan (PDF)
- 🤖 Prediksi pendapatan menggunakan AI/ML

## 🏗️ Architecture

Project ini menggunakan **Hexagonal Architecture (Clean Architecture)** dengan **Factory Pattern**:

```
┌──────────────────────────────────────────────────────┐
│                    ADAPTERS (Driving)                 │
│  ┌─────────────────┐    ┌──────────────────────────┐ │
│  │   FastAPI API    │    │   Streamlit Web (Views)  │ │
│  │   /api/v1/*      │    │   Dashboard, Forms, etc  │ │
│  └────────┬─────────┘    └────────────┬─────────────┘ │
│           │                           │               │
│  ┌────────▼───────────────────────────▼─────────────┐ │
│  │              APPLICATION LAYER                    │ │
│  │         DTOs, Services, Use Cases                 │ │
│  └────────────────────┬─────────────────────────────┘ │
│                       │                               │
│  ┌────────────────────▼─────────────────────────────┐ │
│  │               DOMAIN LAYER (Core)                 │ │
│  │      Entities, Repository Interfaces (Ports)      │ │
│  └────────────────────┬─────────────────────────────┘ │
│                       │                               │
│  ┌────────────────────▼─────────────────────────────┐ │
│  │           INFRASTRUCTURE (Driven Adapters)        │ │
│  │    SQLAlchemy Models, Repository Implementations  │ │
│  │              PostgreSQL, External APIs             │ │
│  └──────────────────────────────────────────────────┘ │
└──────────────────────────────────────────────────────┘
```

## 📁 Project Structure

```
fin-management/
├── pyproject.toml              # Dependencies & project config
├── .env.example                # Environment variables template
├── docker-compose.yml          # Docker orchestration
├── Dockerfile.api              # FastAPI container
├── Dockerfile.web              # Streamlit container
├── alembic.ini                 # Database migrations config
├── alembic/
│   ├── env.py                  # Async migration environment
│   └── versions/               # Migration scripts
│
└── src/app/
    ├── main.py                 # FastAPI entry point
    ├── streamlit_app.py        # Streamlit entry point
    ├── config.py               # Settings (pydantic-settings)
    │
    ├── domain/                 # 🟢 Core business logic (no deps)
    │   ├── entities/           # Business objects (User, Transaction)
    │   └── repositories/       # Abstract interfaces (Ports)
    │
    ├── application/            # 🔵 Use cases & orchestration
    │   ├── dtos/               # Request/Response schemas
    │   └── services/           # Business logic services
    │
    ├── infrastructure/         # 🟠 External adapters (DB, APIs)
    │   ├── database/           # SQLAlchemy engine & session
    │   ├── models/             # ORM table models
    │   └── repositories/       # Concrete repository implementations
    │
    └── adapters/               # 🔴 Driving adapters (HTTP + UI)
        ├── factory.py          # AppFactory (Factory Pattern)
        ├── api/v1/             # FastAPI routes
        └── web/                # Streamlit pages & components
```

## 🛠️ Tech Stack

| Component     | Technology                       |
|---------------|----------------------------------|
| Language      | Python 3.13                      |
| API Framework | FastAPI                          |
| Frontend      | Streamlit                        |
| Database      | PostgreSQL 16                    |
| ORM           | SQLAlchemy 2.0 (async)           |
| Migrations    | Alembic                          |
| Auth          | JWT (PyJWT) + bcrypt             |
| Config        | pydantic-settings                |
| Package Mgr   | uv                               |
| Container     | Docker + Docker Compose          |

## 🚀 Quick Start

### Prerequisites

- Python 3.13+
- [uv](https://docs.astral.sh/uv/getting-started/installation/) (package manager)
- PostgreSQL 16+ (or Docker)

### 1. Clone & Setup

```bash
git clone <repo-url>
cd fin-management

# Copy environment variables
cp .env.example .env
# Edit .env with your database credentials and secret key
```

### 2. Install Dependencies

```bash
# Install uv if you haven't
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install all dependencies
uv sync
```

### 3. Setup Database

```bash
# Start PostgreSQL (if using Docker)
docker compose up db -d

# Run migrations
uv run alembic upgrade head
```

### 4. Run the Application

**API (FastAPI):**
```bash
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8001
```
→ API: http://localhost:8001
→ Docs: http://localhost:8001/docs

**Web (Streamlit):**
```bash
uv run streamlit run src/app/streamlit_app.py
```

### 5. Run with Docker (Alternative)

```bash
# Build and start all services
docker compose up --build

# Or run in background
docker compose up --build -d
```

| Service    | URL                    |
|------------|------------------------|
| API        | http://localhost:8001   |
| API Docs   | http://localhost:8001/docs |
| Web UI     | http://localhost:8501   |
| PostgreSQL | localhost:5432         |

## 🗃️ Database Migrations

```bash
# Create a new migration (after model changes)
uv run alembic revision --autogenerate -m "description of changes"

# Apply all pending migrations
uv run alembic upgrade head

# Rollback one migration
uv run alembic downgrade -1

# View migration history
uv run alembic history
```

## 🔑 Environment Variables

| Variable                      | Description                    | Default                          |
|-------------------------------|--------------------------------|----------------------------------|
| `DATABASE_URL`                | PostgreSQL connection string   | `postgresql+asyncpg://...`       |
| `SECRET_KEY`                  | JWT signing secret             | `change-me-...`                  |
| `JWT_ALGORITHM`               | JWT algorithm                  | `HS256`                          |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token expiration (minutes)     | `30`                             |
| `API_BASE_URL`                | Backend URL for Streamlit      | `http://localhost:8001`          |
| `APP_ENV`                     | Environment (dev/production)   | `development`                    |
| `DEBUG`                       | Enable debug mode              | `true`                           |

## 📐 Conventions

### Code Style
- **Formatter/Linter**: [Ruff](https://docs.astral.sh/ruff/) (configured in `pyproject.toml`)
- **Line length**: 120 characters
- **Imports**: sorted by isort rules via Ruff

### Git Branch Strategy
```
main          ← production-ready code
├── develop   ← integration branch
│   ├── feature/FR-01-input-transaksi
│   ├── feature/FR-03-manage-transaksi
│   └── feature/FR-08-authentication
└── hotfix/*  ← emergency fixes
```

### Architecture Rules
1. **Domain layer** has ZERO external dependencies — only pure Python
2. **Application layer** may depend on Domain, never on Infrastructure
3. **Infrastructure layer** implements Domain interfaces (Ports → Adapters)
4. **Adapters layer** is the entry point — wires everything together via Factory

## 👥 Team

| Name                      | Role               |
|---------------------------|---------------------|
| Ana Zulfia                | Project Manager     |
| Akbar Palekori            | Business Analyst    |
| Rico Andrian Firmansyah   | System Analyst      |
| M. Raditya Faturahman     | Back End            |
| Hellmina Enjelina Fitri   | Back End            |
| Dorkas Santania Oey       | Front End           |
| Tri Nugraha Prawira       | Front End           |
| Muhammad Rama Refiando    | Quality Assurance   |
| Abdurrohman Robbany       | Technical Writer    |
| Wahyu Pratama             |                     |
