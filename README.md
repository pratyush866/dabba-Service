# dabba-Service

**Live Dashboard:** https://pratyush866.github.io/dabba-Service/ *(once GitHub Pages is enabled on `main`)*

Market sizing, AICTE seat-matrix audit, and monthly revenue model for launching a student dabba (tiffin) service across **19 AICTE-approved / DTE-listed engineering colleges** in Nashik district (**10,710** reported annual UG intake).

## Key Highlights
- **Grouped Target Campus:** Sandip Foundation Campus, Mahiravani (`SITRC 960 + SIEM 720 = 1,680`), surpassing individual leaders K. K. Wagh (`1,140`) and MVP KBTCOE (`1,020`).
- **Monthly Revenue Estimate:** `₹1,42,560/month` for Mahiravani campus (`~54` rounded daily orders × 22 days × ₹120) vs. `₹9,05,520/month` across Nashik district (`~343` rounded daily orders).
- **Kitchen Location Decision:** Mahiravani on Trimbak Road (outside Sandip Foundation Campus gate), serving ~15.7% of the district's engineering intake in one concentrated semi-rural hostel/PG zone.

## Package Structure (`dabba-exercise-1/`)
- `index.html` — Interactive Dark/Light UI dashboard with live revenue simulator, AICTE `[VERIFY]` audit table, SVG/PNG chart view, and auto-synced submission generator.
- `nashik_colleges.csv` & `nashik_colleges.md` — 19-college Nashik district dataset with `[VERIFY]` flags for course-file/AICTE cross-checking.
- `generate_chart.py` & `nashik_chart.png` — 300-DPI Matplotlib campus intake comparison chart (Y-axis starting strictly at `0`).
- `money_calc.md` — Step-by-step arithmetic and rounding verification.
- `submission_form.txt` — Pre-filled submission text matching all required Exercise 1 blanks.
