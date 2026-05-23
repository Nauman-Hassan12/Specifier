# Specfier

**Specfier** is an AI-powered PC & Laptop Recommendation & Performance Intelligence Platform. It serves as an intelligent hardware advisor, assisting users in making informed decisions when choosing a PC or laptop, understanding gaming performance, analyzing future-proofing, evaluating AI/ML capabilities, and estimating FPS in games.

## 🚀 Repository Structure

This repository is organized as a monorepo:

- **`/frontend`**: A modern Next.js + React web application built with TypeScript, Tailwind CSS, and shadcn/ui.
- **`/backend`**: A high-performance FastAPI (Python) service that handles deterministic calculations, FPS estimation, bottleneck analysis, and power supply recommendation.
- **`/docs`**: Contains the comprehensive Product and Technical Requirements Document (PRD/TRD).
- **`/src`**: Data directory for local database scripts and hardware datasets.

## 🛠️ Tech Stack

### Frontend
- **Framework:** Next.js (App Router)
- **Language:** TypeScript
- **Styling:** Tailwind CSS & Framer Motion
- **UI Components:** shadcn/ui

### Backend
- **Framework:** FastAPI (Python)
- **API type:** REST API with Pydantic request/response validation
- **Deployment-ready:** Railway-compatible config (`railway.toml`)

---

## 💻 Getting Started

### Backend Setup (FastAPI)

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the FastAPI development server:
   ```bash
   uvicorn main:app --reload
   ```
   The API will be available at `http://127.0.0.1:8000` with interactive Swagger docs at `http://127.0.0.1:8000/docs`.

### Frontend Setup (Next.js)

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```
2. Install npm dependencies:
   ```bash
   npm install
   ```
3. Start the Next.js development server:
   ```bash
   npm run dev
   ```
   The frontend will run at `http://localhost:3000`.

---

## 📈 System Algorithms & Logic

The API provides deterministic calculation endpoints for hardware intelligence:
- **Bottleneck Calculator:** Identifies CPU/GPU pairing mismatches using normalized performance scores.
- **FPS Prediction:** Dynamic gaming performance scaling using anchor presets, resolution multipliers, CPU modifiers, and RAM penalties.
- **Power Consumption:** Estimates total system wattage and recommends PSU tier with a 35% safety headroom.
- **Recommendations:** Classifies budgets into tiers (Ultra Budget, Mid-Range, Flagship) to guide hardware acquisition.
