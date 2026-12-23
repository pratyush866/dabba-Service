# Monthly Dabba Revenue Calculation (`money_calc.md`)

**Assumptions (per Exercise 1 brief):**
- Metric used consistently across table, chart, math, and form: **Annual UG Engineering Intake** (`[VERIFY]` against course file & AICTE EoA)
- Hostel / PG resident share = **40%** (`0.40`)
- Dabba conversion among hostel/PG students = **8%** (`0.08`)
- Working days per month = **22 days**
- Price per dabba = **₹120**
- Monthly revenue per daily dabba order = `22 × ₹120` = **₹2,640**

---

## 1. Chosen Campus: Sandip Foundation Campus, Mahiravani (SITRC + SIEM)

**Campus Total:**
$$\text{Sandip Foundation Campus} = \text{SITRC } (960) + \text{SIEM } (720) = 1,680 \text{ students}$$

### Step-by-Step Arithmetic

1. **40% live in hostels or PGs:**
   $$1,680 \times 0.40 = 672 \text{ students}$$
   *(Verification: $1,680 \times 4 / 10 = 6,720 / 10 = 672$)*

2. **8% of hostel/PG students order a dabba:**
   $$672 \times 0.08 = 53.76 \text{ orders/day}$$
   *(Verification: $672 \times 8 = 5,376 \rightarrow 5,376 / 100 = 53.76$)*
   - **Rounded to whole daily dabba orders:** **54 orders/day**

3. **Monthly revenue (`orders × 22 days × ₹120`):**
   - **With whole-order rounding (`54` orders):**
     - Step A: `54 × 22` = `1,188` dabbas/month
     - Step B: `1,188 × ₹120` = **₹1,42,560 / month**
     - *(Cross-check: `54 × ₹2,640` = `(50 × 2,640) + (4 × 2,640)` = `1,32,000 + 10,560` = `₹1,42,560`)*
   - **Exact unrounded (`53.76` orders):**
     - Step A: `53.76 × 22` = `1,182.72` dabbas/month
     - Step B: `1,182.72 × ₹120` = **₹1,41,926.40 / month**
     - *(Cross-check: `53.76 × ₹2,640` = `₹1,41,926.40`)*

---

## 2. All of Nashik District (19 AICTE-Approved Colleges)

**District Total:** **10,710 students** (`[VERIFY]` against course file)

### Step-by-Step Arithmetic

1. **40% live in hostels or PGs:**
   $$10,710 \times 0.40 = 4,284 \text{ students}$$
   *(Verification: $10,710 \times 4 / 10 = 42,840 / 10 = 4,284$)*

2. **8% of hostel/PG students order a dabba:**
   $$4,284 \times 0.08 = 342.72 \text{ orders/day}$$
   *(Verification: $4,284 \times 8 = 34,272 \rightarrow 34,272 / 100 = 342.72$)*
   - **Rounded to whole daily dabba orders:** **343 orders/day**

3. **Monthly revenue (`orders × 22 days × ₹120`):**
   - **With whole-order rounding (`343` orders):**
     - Step A: `343 × 22` = `7,546` dabbas/month
     - Step B: `7,546 × ₹120` = **₹9,05,520 / month**
     - *(Cross-check: `343 × ₹2,640` = `(300 × 2,640) + (40 × 2,640) + (3 × 2,640)` = `7,92,000 + 1,05,600 + 7,920` = `₹9,05,520`)*
   - **Exact unrounded (`342.72` orders):**
     - Step A: `342.72 × 22` = `7,539.84` dabbas/month
     - Step B: `7,539.84 × ₹120` = **₹9,04,780.80 / month**
     - *(Cross-check: `342.72 × ₹2,640` = `₹9,04,780.80`)*

---

## 3. Quick Comparison Summary

| Scope | Total Intake | 40% Hostel/PG | 8% Dabba Orders/Day | Monthly Revenue (Rounded Orders) | Monthly Revenue (Exact Unrounded) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Sandip Foundation Campus (SITRC + SIEM)** | **1,680** | **672** | **54** *(exact: 53.76)* | **₹1,42,560** | ₹1,41,926.40 |
| **Nashik District (All 19 Colleges)** | **10,710** | **4,284** | **343** *(exact: 342.72)* | **₹9,05,520** | ₹9,04,780.80 |
| **Campus Share of District Market** | **15.69%** | **15.69%** | **15.74%** *(rounded)* | **15.74%** | **15.69%** |

> **Note:** All figures above use annual 1st-year sanctioned UG intake (`1,680` and `10,710`) so every number stays strictly consistent with `nashik_colleges.csv`, `nashik_chart.png`, and `submission_form.txt`. (In practice, a full 4-year B.E./B.Tech campus population is ~4× annual intake, which would multiply potential addressable demand accordingly.)
