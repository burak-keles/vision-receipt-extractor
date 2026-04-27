# 🧾 Invoice & Receipt AI Processor

> **Unstructured → Structured Data Pipeline** powered by Google Gemini Vision

An AI-powered application that extracts structured financial data from invoice and receipt images. Upload a photo of any receipt or invoice and get back perfectly typed JSON — vendor name, date, totals, taxes, currency, and all line items — stored in a relational database for further analysis.

---

## 🚀 The Business Problem

In enterprise environments, processing physical receipts and PDF invoices is a manual, error-prone, and expensive task. This application solves the problem by providing a seamless **Unstructured-to-Structured Data Pipeline**.

It uses Vision LLMs forced by strict Pydantic schemas to extract precise financial data and stores it in a relational database for Business Intelligence (BI) usage.

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **Backend** | Python 3.13, FastAPI, Pydantic v2 |
| **AI** | Google Gemini Vision (`google-genai` SDK) with Structured Outputs |
| **Database** | SQLite via SQLModel (SQLAlchemy) |
| **Frontend** | Nuxt 4, Vue 3 Composition API, Nuxt UI v4, Tailwind CSS v4 |
| **Package Manager** | `uv` (backend), `npm` (frontend) |
| **DevOps** | Docker & docker-compose |

---

## 🧠 Features

### AI & Extraction
- **Vision-to-JSON** — Upload JPG, PNG, WEBP or PDF and get guaranteed, perfectly typed JSON
- **Structured Outputs** — Gemini is forced via Pydantic schema to return exact fields (no hallucinations)
- **Model Selector** — Choose between multiple Gemini models directly in the UI (loaded dynamically from backend)
- **PDF Support** — PDFs are automatically converted to images before extraction

### UI / UX
- **Upload Confirmation** — Confirmation dialog before sending to AI
- **Split-Screen Review** — View original document alongside extracted data side by side
- **Fullscreen Image Zoom** — Click on the document image to view it in fullscreen
- **Editable Fields** — All extracted fields and line items are editable after extraction
- **Save Confirmation** — Confirmation dialog before saving changes to the database
- **Add / Remove Line Items** — Manually add or delete line items
- **Recent Invoices** — Last 5 processed invoices shown directly on the upload page
- **Dashboard** — Full table view of all invoices with stats (total count, total amount, latest scan)
- **Uploads Manager** — Grid view of all uploaded files with thumbnail preview
- **Delete with Confirmation** — Delete invoices with a confirmation dialog (everywhere)
- **Help Modal** — Step-by-step guide accessible via the `?` button in the header
- **Dark / Light Mode** — Toggle via the header button

### Architecture
- **Modular Frontend** — Reusable composables (`useInvoiceList`, `useFormatters`, `useDeleteConfirm`) and generic components (`AppEmptyState`, `AppConfirmModal`, `InvoiceDetailView`)
- **Clean Backend** — Separation of API routes, business logic, and database operations

---

## ⚙️ Setup & Configuration

### 1. Get a Gemini API Key

Get your free API key at: **https://aistudio.google.com/app/apikey**

### 2. Configure Environment Variables

```bash
# Copy the example file
cp backend/.env.example backend/.env

# Edit backend/.env and set your key:
GEMINI_API_KEY=your_api_key_here
```

### 3a. Run Locally (Development)

**Backend:**
```bash
cd backend
uv run uvicorn app.main:app --reload --port 8000
```

**Frontend:**
```bash
cd frontend
npm run dev
```

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs (Swagger): http://localhost:8000/docs

### 3b. Run with Docker

```bash
# Set your API key as an environment variable
export GEMINI_API_KEY=your_api_key_here

# Start both services
docker compose up --build
```

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/api/v1/invoices/process?model=...` | Upload image/PDF → AI extraction → DB save |
| `GET` | `/api/v1/invoices` | List all processed invoices |
| `GET` | `/api/v1/invoices/{id}` | Get single invoice with line items |
| `PUT` | `/api/v1/invoices/{id}` | Update invoice fields and line items |
| `DELETE` | `/api/v1/invoices/{id}` | Delete invoice + image file |
| `GET` | `/api/v1/models` | List available Gemini models |
| `GET` | `/uploads/{filename}` | Serve original uploaded image |
| `GET` | `/health` | Health check |

### Extraction Schema (Gemini Structured Output)

```json
{
  "vendor_name": "string",
  "date": "YYYY-MM-DD",
  "total_amount": 0.0,
  "tax_amount": 0.0,
  "currency": "EUR",
  "items": [
    { "description": "string", "price": 0.0 }
  ]
}
```

---

## 📁 Project Structure

```
vision-receipt-extractor/
├── backend/
│   ├── app/
│   │   ├── api/v1/invoices.py      # REST endpoints (CRUD + models)
│   │   ├── models/
│   │   │   ├── db.py               # SQLModel DB tables (Invoice, InvoiceItem)
│   │   │   └── schemas.py          # Pydantic schemas (extraction + API)
│   │   ├── services/
│   │   │   ├── gemini_service.py   # Gemini Vision integration
│   │   │   └── invoice_service.py  # Business logic (process, update, delete)
│   │   ├── db/session.py           # SQLite engine + session factory
│   │   ├── config.py               # Settings + AVAILABLE_MODELS
│   │   └── main.py                 # FastAPI app (CORS, static files, routers)
│   ├── pyproject.toml              # uv dependencies
│   ├── .env.example                # Environment variable template
│   └── Dockerfile
│
├── frontend/
│   ├── app/
│   │   ├── pages/
│   │   │   ├── index.vue           # Upload page (dropzone + model selector + recent)
│   │   │   ├── dashboard.vue       # Dashboard (stats + invoice table)
│   │   │   ├── uploads.vue         # Uploads manager (grid view)
│   │   │   └── invoice/[id].vue    # Invoice detail page
│   │   ├── components/
│   │   │   ├── app/                # Generic: AppEmptyState, AppConfirmModal
│   │   │   ├── invoice/            # InvoiceDetailView, InvoiceDataForm, InvoiceImagePreview
│   │   │   ├── dashboard/          # DashboardStatsBar, DashboardInvoiceTable, RecentInvoicesList
│   │   │   ├── upload/             # UploadDropzone, UploadLoadingState
│   │   │   └── layout/             # AppHeader, AppFooter, AppHelpModal
│   │   ├── composables/
│   │   │   ├── useInvoiceApi.ts    # All API calls
│   │   │   ├── useInvoiceUpload.ts # Upload state management
│   │   │   ├── useInvoiceList.ts   # List loading + delete logic
│   │   │   ├── useDeleteConfirm.ts # Generic delete confirmation
│   │   │   └── useFormatters.ts    # Date + currency formatting
│   │   └── types/invoice.ts        # TypeScript interfaces
│   └── Dockerfile
│
├── docker-compose.yml
└── README.md
```

---

## 🤖 Switching AI Models

The available models are defined in `backend/app/config.py`:

```python
AVAILABLE_MODELS = [
    "gemini-3-flash-preview",
    "gemini-3.1-pro-preview",
    "gemini-3.1-flash-lite-preview",
]
DEFAULT_MODEL = "gemini-3-flash-preview"
```

To add or change models, edit this list and restart the backend. The frontend loads the model list dynamically from `GET /api/v1/models` — no frontend changes needed.

---

## 📄 License

MIT
