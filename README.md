# Stock Market Data Pipeline
Automated ELT pipeline delivering daily equity data (AAPL, GOOGL) from API to dashboard.

---

## Architecture

Alpha Vantage API → Airflow (daily @ 6AM) → PostgreSQL → Metabase

## Tech Stack
| Tool | Role |
|---|---|
| Apache Airflow 2.9 | Orchestration & scheduling |
| PostgreSQL 15 | Storage |
| Python 3.12 | Extract & load scripts |
| Docker Compose | Containerized infrastructure |
| Metabase | BI dashboard |

---

## Key Engineering Decisions
- **Idempotent loads** via `ON CONFLICT (symbol, trade_date) DO NOTHING` — safe to re-run or backfill without duplicates
- **Parallel execution** — AAPL and GOOGL processed as concurrent Airflow tasks
- **Retry logic** — 1 automatic retry per task on transient failures

---

## Quick Start

**Prerequisites:** Docker Desktop, Git

```bash
# Clone
git clone https://github.com/FahadiHassan2494/stock-market-pipeline.git
cd stock-market-pipeline

# Configure
cp .env.example .env        # Add your Alpha Vantage API key

# Run
docker-compose up -d        # Airflow → localhost:8080 | Metabase → localhost:3000
```

Get a free API key at: https://www.alphavantage.co/support/#api-key

---

## Author
**Mohammad Fahad Hassan** · [GitHub](https://github.com/FahadiHassan2494) · [LinkedIn](https://linkedin.com/in/mohammad-fahad-hassan-0111b22a0/)