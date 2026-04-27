# vision-receipt-extractor
An AI powered pipeline extracting structured JSON data from unstructured invoices and receipts using FastAPI, Nuxt 3, and Gemini Vision.

## 🚀 The Business Problem
In enterprise environments, processing physical receipts and PDF invoices is a manual, error-prone, and expensive task. This application solves the problem by providing a seamless **Unstructured-to-Structured Data Pipeline**. 

It uses Vision LLMs forced by strict Pydantic schemas to extract precise financial data (vendor, taxes, totals, line items) and stores it in a relational database for further Business Intelligence (BI) usage.

## 🛠️ Tech Stack & Architecture

* **Backend:** Python 3.13, FastAPI
* **AI Orchestration:** Google Gemini (Vision) with **Structured Outputs** (Pydantic v2)
* **Database:** SQLite (SQLAlchemy / SQLModel)
* **Frontend:** Nuxt 3, Vue 3 Composition API, Tailwind CSS, Pinia

## 🧠 Core Features
1. **Vision-to-JSON:** Upload images/PDFs and get guaranteed, perfectly typed JSON back.
2. **Domain-Driven Design:** Clean separation of API routes, business logic, and database operations.
3. **Dual-View UI:** A split-screen interface allowing users to view the original document alongside the extracted data for manual review.