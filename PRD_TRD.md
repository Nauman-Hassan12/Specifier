# Product and Technical Requirements Document (PRD/TRD)
## AI-Powered PC & Laptop Recommendation & Performance Intelligence Platform

---

## 1. Project Overview
This project aims to build a modern, AI-powered web platform that serves as an intelligent hardware advisor. It assists users in making informed decisions when choosing a PC or laptop, understanding gaming performance, analyzing future-proofing, evaluating AI/ML capabilities, and estimating FPS in games. The platform centralizes hardware intelligence to simplify complex purchasing decisions.

---

## 2. Problem Statement
The hardware market is highly complex and confusing for average consumers and even professionals. Existing platforms are often overly technical, biased, or narrow in scope. Users struggle with bottleneck identification, evaluating AI workload capabilities, understanding price-to-performance ratios, and future-proofing. This platform solves these problems through intelligent, AI-driven recommendations and comprehensive benchmark analysis.

---

## 3. Target Audience & User Personas
The platform serves a wide variety of users with distinct priorities:
- **Competitive Gamer:** Prioritizes high FPS, low latency, competitive settings, and strong GPU value.
- **AI Research Student:** Prioritizes CUDA support, VRAM capacity, multitasking, and future upgradeability.
- **Budget University Student:** Prioritizes affordability, battery life, long-term usability, and balanced performance.
- **Content Creator:** Prioritizes rendering performance, storage speed, multitasking, and streaming capability.
- **First-Time PC Buyer:** Prioritizes simplicity, guidance, compatibility safety, and clear explanations.
- **Developers:** Needing virtualization capabilities, fast compilation, DevOps compatibility, and multitasking.

---

## 4. Product Requirements (Functional Features)

### 4.1. Smart Recommendation Engine
- **Purpose:** Guides the user through a curated flow to recommend the best system.
- **User Flow:** Select Form Factor -> Input Preferences -> Output recommendations with explanations, upgrade paths, and future-proof score.

### 4.2. FPS Prediction Engine
- **Purpose:** Estimates gaming performance dynamically via interpolation and scaling algorithms.
- **Prediction Accuracy Expectations:** 
  - ±5–10% variance for directly benchmarked combinations.
  - ±10–20% for interpolated or extrapolated combinations.
  - *Disclaimer:* The platform will clearly communicate that estimates are not guaranteed real-world results (affected by drivers, thermals, patches, RAM speed, background apps, etc.).

### 4.3. System Build Analyzer & Evaluator
- **System Build Analyzer:** Evaluates existing/planned configurations, providing a Gaming Score, AI Score, Productivity Score, and bottleneck analysis.
- **Used PC/Laptop Evaluator:** Assesses second-hand hardware value, outputting Fair Market Value (FMV) and risk analysis.

### 4.4. Hardware Categorization & Benchmark Strategy
- **Hardware Categorization:** Hardware will be categorized using generation, architecture, performance tier, VRAM class, AI capability tier, thermal class, and power consumption class to improve filtering and comparisons.
- **Benchmark Coverage:** Initial coverage prioritizes popular GPUs, mainstream CPUs, widely played games, and common resolutions. Future expansion includes indie games, older hardware, and community submissions.

### 4.5. AI Tools
- **AI Workload Analyzer:** Evaluates VRAM sufficiency, CUDA/Tensor core capabilities, and Inference/Training performance for Stable Diffusion and LLMs.
- **AI Chat Assistant:** Natural language interface for custom hardware queries.

### 4.6. Core Analytical Tools
- **Future-Proofing Engine:** Estimates longevity based on DDR5, PCIe gen, VRAM, and socket.
- **Bottleneck Calculator:** Identifies component mismatches.
- **Power Consumption Analyzer:** Estimates wattage and recommends PSU.
- **Compatibility Checker:** Validates socket, RAM, PSU, and physical clearance.

---

## 5. Technical Requirements (TRD)

### 5.1. System Architecture & Tech Stack
- **Frontend:** Next.js, TypeScript, Tailwind CSS, Framer Motion, shadcn/ui.
- **Backend:** FastAPI (Python) for REST endpoints.
- **Database:** PostgreSQL (primary data), Redis (caching).
- **AI Layer:** OpenAI API / Gemini API.
- **Hosting/Deployment:** Vercel (Frontend), Supabase/Railway (Backend & DB).

### 5.2. Frontend State Management
- **Strategy:** React hooks for local engine execution, Context API or Zustand for shared application state, and memoization for expensive calculations to minimize unnecessary re-renders and maintain predictable UI behavior.

### 5.3. Caching Strategy
- **Strategy:** Cache benchmark lookups, recommendations, hardware metadata, and FPS calculations. Implementations include React memoization, localStorage, or IndexedDB for the MVP, and Redis for future backend versions.

### 5.4. Future Backend Migration Plan
- **MVP Architecture:** Intentionally uses local JSON datasets for simplicity, portability, and easier deployment.
- **Migration:** Future modular versions will migrate to PostgreSQL, Supabase, benchmark ingestion APIs, and cloud-hosted analytical services.

### 5.5. Database Schema Structure
- **Tables:** `users`, `gpus`, `cpus`, `games`, `benchmarks`.

---

## 6. Non-Functional Requirements (NFR)

### 6.1. Design, UX & Accessibility
- **Aesthetic:** "Dark mode first," futuristic, gaming-inspired, data-rich but uncluttered.
- **Visualizations:** Emphasize visual clarity using FPS charts, gauge meters, thermal indicators, bottleneck bars, and future-proof meters. Charts must remain readable on all devices.
- **Accessibility:** Keyboard navigation, semantic HTML, accessible labels, screen reader compatibility, high contrast readability, and text-based alternatives for charts.
- **Mobile Responsiveness:** Must remain fully functional on mobile/tablets with stacked layouts, touch-friendly controls, collapsible result cards, and optimized chart rendering.

### 6.2. Input Validation & Security
- **Validation:** Strict validation of hardware compatibility, numeric ranges, malformed input, and unsupported combinations.
- **Future Backend Security:** API validation, request sanitization, rate limiting, abuse prevention, and telemetry monitoring.

### 6.3. Error Handling Strategy
- **Resilience:** Gracefully handle unsupported combinations, missing data, incomplete submissions, and invalid inputs.
- **Fallback:** Display meaningful error messages, provide alternative recommendations, and avoid application crashes.

### 6.4. Analytics & Observability
- **Tracking:** Collect anonymous analytics on popular GPU searches, common builds, failed requests, AI assistant usage, and benchmark frequency to improve recommendation quality.

---

## 7. Testing Strategy
- **Unit Testing:** Independently test engine functions (FPS calculations, bottleneck formulas, future-proof scoring, PSU calculations, recommendation ranking).
- **Integration Testing:** Validate interoperability between engines, consistent recommendation outputs, proper score aggregation, and compatibility validation flows.
- **UI Testing:** Verify responsiveness, accessibility, chart rendering, form validation, and mobile usability.
- **Manual Validation:** Cross-check FPS estimates and hardware recommendations against real-world benchmark videos, review websites, and documentation.

---

## 8. Development Phases & MVP Scope

### Phase 1: Foundation (MVP Core)
- UI design system setup.
- Basic Recommendation Engine and System Build Analyzer (using local JSON).

### Phase 2: FPS & Analytics System
- Populate benchmark database.
- Develop FPS Prediction Logic, resolution scaling, and bottleneck algorithms.

### Phase 3: AI Integration
- Integrate LLMs for dynamic hardware explanations and AI Chat Assistant.

### Phase 4: Advanced Features (Post-MVP)
- Used PC Evaluator, benchmark crowdsourcing, live pricing APIs.

---

## 9. Risks & Technical Challenges
- **Data Accuracy & Collection:** Gathering and maintaining accurate benchmark data.
- **AI Hallucinations:** Preventing factually incorrect hardware advice.
- **Compatibility Matrix:** Accurately mapping physical and architectural compatibility.

---

## 10. Long-Term Vision
The ultimate goal is to evolve the platform into an intelligent hardware advisor, benchmark ecosystem, AI workload consultant, gaming optimization assistant, and centralized hardware intelligence system.

**Future Expansions Include:**
- **Machine Learning Integration:** ML-based FPS prediction, recommendation personalization, benchmark interpolation models, automated hardware ranking, pricing prediction models, and user behavior learning.
- **Marketplace Integration:** Live pricing, PC marketplace connections, and upgrade planning.
- **User Ecosystem:** User accounts, benchmark crowdsourcing, and cloud synchronization.

---

## 11. Recommended Folder Structure
```text
/
├── frontend/             # Next.js UI, components, and state management
├── backend/              # FastAPI application and route handlers
├── database/             # Prisma/Alembic migrations and seed scripts
├── benchmark-engine/     # Logic for FPS estimation and scaling
├── recommendation-engine/# Logic for scoring and matching user profiles
├── ai-engine/            # Prompts and LLM integration utilities
├── scrapers/             # Scripts for gathering specs and pricing
└── docs/                 # Project documentation (PRD, API specs)
```

---

## 12. Engineering Philosophy & Principles
- **Deterministic Logic First:** Core calculations must be deterministic. Benchmark-backed estimation over hallucinated prediction.
- **AI Explains, Algorithms Decide:** The AI's role is to explain, summarize, and personalize. It should not make the core hardware selections or FPS predictions.
- **Explainability:** Every recommendation must be transparent and mathematically explainable.
- **Modularity:** The engine architecture must be highly modular to support future ML integration without major rewrites.

---

## 13. Core Algorithms & System Logic

### 13.1. FPS Prediction System
- **Approach A — Benchmark Lookup (MVP):** Use real benchmark datasets (e.g., exact matches for CPU, GPU, Game, Resolution, Preset).
- **Approach B — Interpolation Engine:** If an exact match doesn't exist, interpolate based on GPU score, VRAM, architecture, and memory bandwidth (e.g., 4060 Ti ≈ midpoint between 4060 and 4070).
- **Formula:** `Predicted FPS = Base Benchmark FPS × Resolution Multiplier × Preset Multiplier × CPU Modifier × RAM Modifier`

**Multipliers & Calculations:**
- **Resolution:** 720p (1.35x), 1080p (1.00x), 1440p (0.62x), 4K (0.36x).
- **Presets:** Low (1.45x), Medium (1.25x), High (1.00x), Ultra (0.82x), RT Ultra (0.55x).
- **1% Lows:** `Average FPS × (0.72 to 0.82)`, adjusted for CPU/RAM limits.
- **DLSS/FSR:** Recommends upscaling if FPS < Target. Gain estimates: Quality (25-35%), Balanced (40-50%), Performance (60-80%).
- **RAM Penalty:** 8GB (-20%), 16GB (Baseline), 32GB (+3%), 64GB (+5%). DDR5 Bonus: +2% to +8%.
- **VRAM Overflow Penalty:** If Required > Available -> Minor (-10%), Moderate (-20%), Severe (-35%).
- **CPU Bottleneck:** `((GPU Score - CPU Score) / GPU Score) × 100`. Severity: 0-5% (None), 5-15% (Minor), 15-30% (Moderate), 30%+ (Severe).

### 13.2. Recommendation Engine Logic
**Formula:** `Final Score = Σ(weight × normalized component score (0-100))`
- **Confidence Score:** `Constraint Matches / Total Constraints`

**Weighted Scoring Profiles:**
- **Gamer:** GPU (60%), CPU (20%), RAM (10%), Storage (5%), Future Proof (5%).
- **AI Profile:** VRAM (40%), CUDA/Tensor (25%), CPU (15%), RAM (10%), Storage (10%).
- **Student Profile:** Price Efficiency (40%), Battery Life (20%), Longevity (20%), CPU (10%), RAM (10%).

### 13.3. Future-Proofing & AI Workloads
- **Future-Proof Points System:** DDR5 (+2), PCIe 5.0 (+2), AM5/LGA1851 (+2), 12GB+ VRAM (+2), PSU Headroom (+1), NVMe Gen4+ (+1).
  - *Estimated Lifespan:* 0-3 points (1-2 yrs), 4-6 points (3-4 yrs), 7-8 points (5-6 yrs), 9-10 points (7+ yrs).
- **AI VRAM Minimums:** Stable Diffusion (6GB), 7B LLM (8GB), 13B LLM (12GB), Training (16GB).
- **CUDA Tiers:** None (No AI), Basic CUDA (Beginner AI), Tensor Core (Strong AI inference), Ada/Ampere High-End (Advanced AI workloads).

### 13.4. Other System Logic
- **Power Consumption:** `Total Wattage = CPU + GPU + Mobo + Fans + Storage + RAM`. `Rec PSU = Total Wattage × 1.35`.
- **Used PC Fair Market Value (FMV):** `Base Value × Condition Modifier × Regional Modifier`. (Condition: Like New 1.0, Good 0.85, Fair 0.70, Poor 0.55).

---

## 14. Data Architecture & Ingestion

### 14.1. MVP Data & Ingestion Strategy
- **Sources:** TechPowerUp, Tom's Hardware, Hardware Unboxed, Gamers Nexus, Notebookcheck.
- **Ingestion:** Curated JSON datasets, manually verified. No aggressive live scraping initially to ensure data quality.
- **Future Pipeline:** Web Scraper -> Normalization Layer -> Validation Layer -> Database -> FPS Engine.

### 14.2. Schema Examples
- **GPU Schema:** `id`, `name`, `vram`, `tdp`, `cuda_tier`, `dlss`, `score`, `price`
- **Benchmark Schema:** `cpu`, `gpu`, `game`, `1080p_ultra`, `1440p_ultra`, `4k_ultra`

### 14.3. FastAPI Endpoints (Future)
- `/api/recommend`
- `/api/fps` (Accepts `FPSRequest`, returns `avg_fps`, `low_1_percent`, `bottleneck`, `recommended_upscaling`)
- `/api/analyze`, `/api/ai-workload`, `/api/future-proof`, `/api/used-pc`, `/api/power`
