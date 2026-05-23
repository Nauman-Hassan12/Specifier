from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional

app = FastAPI(
    title="Specfier PC Performance API",
    description="Deterministic PC performance analysis, FPS estimation, and hardware recommendation API.",
    version="1.0.0"
)

# CORS — allow Vercel frontend + local dev
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, restrict to your Vercel domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ─── Request / Response Models ────────────────────────────────────────────────

class BottleneckRequest(BaseModel):
    cpu_score: int       # 1-100 normalised
    gpu_score: int       # 1-100 normalised
    cpu_name: str
    gpu_name: str

class BottleneckResponse(BaseModel):
    bottleneck_percent: float
    limiter: str         # "CPU" | "GPU" | "BALANCED"
    severity: str        # "NONE" | "MINOR" | "MODERATE" | "SEVERE"
    recommendation: str

class FPSRequest(BaseModel):
    gpu_score: int
    anchor_fps: int      # Known benchmark FPS for an anchor GPU
    anchor_score: int    # Anchor GPU score
    cpu_score: int
    ram_gb: int

class FPSResponse(BaseModel):
    estimated_fps: int
    confidence: str
    ram_penalty_applied: bool
    cpu_modifier: float

class PowerRequest(BaseModel):
    cpu_tdp: int
    gpu_tdp: int
    ram_sticks: int
    nvme_count: int
    has_sata: bool

class PowerResponse(BaseModel):
    total_watts: int
    recommended_psu_watts: int
    psu_tier: str
    utilization_percent: float

class RecommendRequest(BaseModel):
    budget_usd: int
    workload: str        # "gaming" | "video_editing" | "ai_ml" | "streaming"
    form_factor: str     # "desktop" | "laptop"
    preferred_resolution: Optional[str] = "1080p"

# ─── Health Checks ───────────────────────────────────────────────────────────

@app.get("/")
def read_root():
    return {"status": "ok", "message": "Specfier PC Performance API v1.0.0 is running."}

@app.get("/api/health")
def health_check():
    return {"status": "healthy", "version": "1.0.0"}

# ─── Bottleneck Endpoint ─────────────────────────────────────────────────────

@app.post("/api/bottleneck", response_model=BottleneckResponse)
def calculate_bottleneck(req: BottleneckRequest):
    """
    PRD §13.1 — CPU Bottleneck Formula:
    ((GPU Score - CPU Score) / GPU Score) × 100
    Severity: 0-5% (None), 5-15% (Minor), 15-30% (Moderate), 30%+ (Severe)
    """
    if req.cpu_score <= 0 or req.gpu_score <= 0:
        raise HTTPException(status_code=422, detail="Scores must be positive integers.")

    if req.cpu_score < req.gpu_score:
        percent = ((req.gpu_score - req.cpu_score) / req.gpu_score) * 100
        limiter = "CPU"
    elif req.gpu_score < req.cpu_score:
        percent = ((req.cpu_score - req.gpu_score) / req.cpu_score) * 100
        limiter = "GPU"
    else:
        percent = 0.0
        limiter = "BALANCED"

    if percent > 30:
        severity = "SEVERE"
    elif percent > 15:
        severity = "MODERATE"
    elif percent > 5:
        severity = "MINOR"
    else:
        severity = "NONE"
        limiter = "BALANCED"

    if severity == "NONE":
        rec = "Excellent pairing! Both components will be fully utilised."
    elif limiter == "CPU":
        rec = f"Your {req.cpu_name} is bottlenecking the {req.gpu_name}. Consider playing at 4K to shift load to the GPU, or upgrade the CPU."
    else:
        rec = f"Your {req.gpu_name} is bottlenecking the {req.cpu_name}. Upgrading the GPU will yield the most performance gain."

    return BottleneckResponse(
        bottleneck_percent=round(percent, 2),
        limiter=limiter,
        severity=severity,
        recommendation=rec
    )

# ─── FPS Estimation Endpoint ─────────────────────────────────────────────────

@app.post("/api/fps", response_model=FPSResponse)
def estimate_fps(req: FPSRequest):
    """
    PRD §13.1 — FPS Prediction System.
    Interpolates FPS using: Predicted FPS = Anchor FPS × (target_score / anchor_score) × CPU_modifier × RAM_modifier
    """
    if req.anchor_score <= 0:
        raise HTTPException(status_code=422, detail="anchor_score must be positive.")

    score_multiplier = req.gpu_score / req.anchor_score

    # RAM penalty from PRD §13.1
    if req.ram_gb <= 8:
        ram_modifier = 0.80
        ram_penalty = True
    elif req.ram_gb >= 32:
        ram_modifier = 1.03
        ram_penalty = False
    else:
        ram_modifier = 1.0
        ram_penalty = False

    # CPU modifier — penalise weak CPUs (score < 50 signals potential bottleneck)
    if req.cpu_score < 40:
        cpu_modifier = 0.88
    elif req.cpu_score < 55:
        cpu_modifier = 0.95
    else:
        cpu_modifier = 1.0

    estimated = int(req.anchor_fps * score_multiplier * ram_modifier * cpu_modifier)

    # Confidence based on score proximity
    diff = abs(req.gpu_score - req.anchor_score)
    if diff <= 5:
        confidence = "HIGH (±5%)"
    elif diff <= 15:
        confidence = "MEDIUM (±10%)"
    else:
        confidence = "LOW (±20%)"

    return FPSResponse(
        estimated_fps=estimated,
        confidence=confidence,
        ram_penalty_applied=ram_penalty,
        cpu_modifier=cpu_modifier
    )

# ─── Power / PSU Endpoint ────────────────────────────────────────────────────

@app.post("/api/power", response_model=PowerResponse)
def calculate_power(req: PowerRequest):
    """
    PRD §13.4 — Power Consumption:
    Total = CPU + GPU + Mobo + Fans + Storage + RAM
    Recommended PSU = Total × 1.35, rounded up to nearest 50W tier.
    """
    total = (
        req.cpu_tdp +
        req.gpu_tdp +
        30 +                            # Mobo
        15 +                            # 3 fans
        (req.nvme_count * 8) +          # NVMe SSDs
        (4 if req.has_sata else 0) +    # SATA SSD/HDD
        (req.ram_sticks * 3)            # RAM sticks
    )

    rec_raw = total * 1.35
    rec_psu = int(-(-rec_raw // 50) * 50)  # Ceiling to nearest 50W

    if rec_psu <= 550:
        tier = "550W Gold 80+"
    elif rec_psu <= 650:
        tier = "650W Gold 80+"
    elif rec_psu <= 750:
        tier = "750W Gold 80+"
    elif rec_psu <= 850:
        tier = "850W Platinum 80+"
    elif rec_psu <= 1000:
        tier = "1000W Platinum 80+"
    else:
        tier = "1200W+ Titanium 80+"

    utilisation = round((total / rec_psu) * 100, 1)

    return PowerResponse(
        total_watts=total,
        recommended_psu_watts=rec_psu,
        psu_tier=tier,
        utilization_percent=utilisation
    )

# ─── Recommendation Endpoint ─────────────────────────────────────────────────

@app.post("/api/recommend")
def get_recommendation(req: RecommendRequest):
    """
    Returns a structured recommendation tier for the given budget and workload.
    Future: will query a database of curated PC builds.
    """
    workload = req.workload.lower()
    budget = req.budget_usd

    if budget < 500:
        tier = "ultra_budget"
        bracket_label = "Ultra Budget ($300-500)"
    elif budget < 800:
        tier = "budget"
        bracket_label = "Budget ($500-800)"
    elif budget < 1200:
        tier = "mid_range"
        bracket_label = "Mid-Range ($800-1200)"
    elif budget < 2000:
        tier = "high_end"
        bracket_label = "High-End ($1200-2000)"
    else:
        tier = "flagship"
        bracket_label = "Flagship ($2000+)"

    return {
        "status": "ok",
        "tier": tier,
        "bracket_label": bracket_label,
        "workload": workload,
        "form_factor": req.form_factor,
        "message": f"Visit the /build-architect page for detailed build recommendations in the {bracket_label} tier.",
        "api_note": "Full database-backed recommendations coming in v2.0"
    }
