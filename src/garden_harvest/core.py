"""Home garden harvest planner: maturity, yield, water balance, kitchen use."""
import math

# crop -> days to maturity, yield kg/plant, harvest window days,
#         water L/week/plant, sun hours wanted, pick every days, kitchen use
CROPS = {
    "tomato":     dict(days=70, yield_kg=4.0, window=21, water=5.0, sun=8, pick=3,
                       kitchen="sauce, salads and salsa; freeze surplus as passata"),
    "lettuce":    dict(days=45, yield_kg=0.4, window=7, water=2.0, sun=6, pick=4,
                       kitchen="salads and wraps; pick outer leaves first"),
    "carrot":     dict(days=75, yield_kg=0.8, window=30, water=3.0, sun=6, pick=7,
                       kitchen="roasts, soups and slaws; tops make pesto"),
    "pepper":     dict(days=80, yield_kg=2.5, window=30, water=4.0, sun=8, pick=5,
                       kitchen="stuffed peppers, stir-fries and relish"),
    "zucchini":   dict(days=55, yield_kg=6.0, window=21, water=6.0, sun=8, pick=2,
                       kitchen="fritters, grills and soups; pick small and often"),
    "basil":      dict(days=40, yield_kg=0.3, window=40, water=2.0, sun=6, pick=5,
                       kitchen="pesto and salads; pinch tips to keep it bushy"),
    "strawberry": dict(days=90, yield_kg=0.6, window=21, water=3.0, sun=8, pick=2,
                       kitchen="eat fresh; jam or freeze the surplus"),
    "cucumber":   dict(days=60, yield_kg=5.0, window=21, water=6.0, sun=8, pick=2,
                       kitchen="salads, tzatziki and quick pickles"),
}

DEMO = {"crop": "tomato", "plants": 6, "days_since_planting": 58,
        "sun_hours": 8, "water_l_per_week": 30}


def plan(data):
    crop = data.get("crop")
    if crop not in CROPS:
        raise ValueError(f"unknown crop: {crop}")
    spec = CROPS[crop]
    plants = float(data.get("plants", 0))
    days = float(data.get("days_since_planting", 0))
    sun = float(data.get("sun_hours", 0))
    water = float(data.get("water_l_per_week", 0))
    if not 1 <= plants <= 10000:
        raise ValueError("plants must be in [1, 10000]")
    if not 0 <= days <= 730:
        raise ValueError("days_since_planting must be in [0, 730]")
    if not 0 <= sun <= 16:
        raise ValueError("sun_hours must be in [0, 16]")
    if not 0 <= water <= 100000:
        raise ValueError("water_l_per_week must be in [0, 100000]")

    sun_factor = min(1.0, sun / spec["sun"]) if spec["sun"] else 1.0
    # Shade slows the clock: effective age is scaled by sunlight received.
    effective_days = days * max(sun_factor, 0.25)
    maturity = min(100.0, effective_days / spec["days"] * 100)
    remaining = spec["days"] - effective_days
    days_to = 0 if remaining <= 0 else math.ceil(remaining / max(sun_factor, 0.25))
    expected = plants * spec["yield_kg"] * (0.7 + 0.3 * sun_factor)
    water_needed = plants * spec["water"]

    warnings = []
    if maturity >= 100:
        warnings.append("harvest_now")
    if sun < spec["sun"] - 2:
        warnings.append("shade")
    if water < water_needed * 0.8:
        warnings.append("thirsty")
    if water > water_needed * 1.5:
        warnings.append("overwater")
    if crop in ("lettuce", "basil"):
        warnings.append("succession")

    return {
        "crop": crop,
        "maturity_pct": round(maturity, 1),
        "days_to_harvest": days_to,
        "harvest_window_days": spec["window"],
        "expected_yield_kg": round(expected, 1),
        "water_needed_l": round(water_needed, 1),
        "water_balance_l": round(water - water_needed, 1),
        "pick_every_days": spec["pick"],
        "kitchen_use": spec["kitchen"],
        "warnings": warnings,
    }
