# 🚗 Sistem Manajemen Keuangan Rental Mobil

> Car Rental Financial Management System — Built with Streamlit + PostgreSQL (Monolith)

## 📋 Overview

Aplikasi pengelolaan keuangan untuk usaha rental mobil yang mencakup:
- ✅ Pencatatan transaksi pemasukan dan pengeluaran
- ✅ Pengelolaan data transaksi (CRUD + soft delete)
- ✅ Perhitungan otomatis pemasukan, pengeluaran, dan profit
- 📊 Visualisasi data keuangan (grafik)
- 📄 Laporan keuangan (PDF)
- 🤖 Prediksi pendapatan menggunakan AI/ML

## 🏗️ Architecture

Project ini menggunakan **Hexagonal Architecture (Clean Architecture)** dalam arsitektur **Monolith**:

```
┌──────────────────────────────────────────────────────┐
│                  STREAMLIT UI (Views)                 │
│            Dashboard, Forms, Charts, Pages            │
│  ┌──────────────────────────────────────────────────┐ │
│  │              APPLICATION LAYER                    │ │
│  │         DTOs, Services (Auth, etc)                │ │
│  └────────────────────┬─────────────────────────────┘ │
│                       │                               │
│  ┌────────────────────▼─────────────────────────────┐ │
│  │               DOMAIN LAYER (Core)                 │ │
│  │      Entities, Repository Interfaces (Ports)      │ │
│  └────────────────────┬─────────────────────────────┘ │
│                       │                               │
│  ┌────────────────────▼─────────────────────────────┐ │
│  │           INFRASTRUCTURE (Adapters)               │ │
│  │    SQLAlchemy Models, Repository Implementations  │ │
│  │                   PostgreSQL                       │ │
│  └──────────────────────────────────────────────────┘ │
└──────────────────────────────────────────────────────┘
```

> **Monolith**: Streamlit langsung memanggil Application Layer → Domain → Infrastructure.
> Satu proses, satu entry point, tidak ada HTTP antara frontend dan backend.

## 📁 Project Structure

```
fin-management/
├── pyproject.toml              # Dependencies & project config
├── .env.example                # Environment variables template
├── docker-compose.yml          # Docker orchestration (app + db)
├── Dockerfile                  # Application container
├── alembic.ini                 # Database migrations config
├── alembic/
│   ├── env.py                  # Migration environment
│   └── versions/               # Migration scripts
│
└── src/app/
    ├── streamlit_app.py        # 🚀 Entry point
    ├── config.py               # Settings (pydantic-settings)
    │
    ├── domain/                 # 🟢 Core business logic (no deps)
    │   ├── entities/           # Business objects (User, Transaction)
    │   └── repositories/       # Abstract interfaces (Ports)
    │
    ├── application/            # 🔵 Use cases & orchestration
    │   ├── dtos/               # Request/Response schemas
    │   └── services/           # Business logic services (Auth)
    │
    ├── infrastructure/         # 🟠 Database adapters
    │   ├── database/           # SQLAlchemy engine & session
    │   ├── models/             # ORM table models
    │   └── repositories/       # Concrete repository implementations
    │
    └── adapters/
        └── web/                # 🔴 Streamlit pages & components
            ├── components/     # Reusable UI widgets
            └── pages/          # Page-level views
```

## 🛠️ Tech Stack

| Component     | Technology                       |
|---------------|----------------------------------|
| Language      | Python 3.13                      |
| Frontend      | Streamlit                        |
| Database      | PostgreSQL 16                    |
| ORM           | SQLAlchemy 2.0 (sync)            |
| Migrations    | Alembic                          |
| Auth          | bcrypt + Streamlit session_state |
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

```bash
uv run streamlit run src/app/streamlit_app.py
```
→ App: http://localhost:8501

### 5. Run with Docker (Alternative)

```bash
# Build and start all services
docker compose up --build

# Or run in background
docker compose up --build -d
```

| Service    | URL                    |
|------------|------------------------|
| App        | http://localhost:8501   |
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

| Variable                  | Description                    | Default                              |
|---------------------------|--------------------------------|--------------------------------------|
| `DATABASE_URL`            | PostgreSQL connection string   | `postgresql+psycopg2://...`          |
| `SECRET_KEY`              | App secret key                 | `change-me-...`                      |
| `SESSION_TIMEOUT_MINUTES` | Session timeout (minutes)      | `30`                                 |
| `APP_ENV`                 | Environment (dev/production)   | `development`                        |
| `DEBUG`                   | Enable debug mode              | `true`                               |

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
4. **Web layer** (Streamlit) imports Application services directly — no HTTP
