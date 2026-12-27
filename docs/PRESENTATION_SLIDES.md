# FedEx Logistics SCMS EDA — Slide Deck Outline (8 Slides, ~5.5 Min)

**Presenter:** Suneel Sai  
**Repository:** `https://github.com/sunilsai8247/fedex-logistics-scms-eda`

---

## Slide 1 — Title & Overview *(0:00 – 0:30)*
- **Title:** FedEx Logistics — Supply Chain & SCMS Delivery History EDA
- **Subtitle:** Optimizing Delivery Timelines, Freight Costs & Risk Across 43 Countries (`2006–2015`)
- **Key Metrics:** **10,324** Shipments · **33** Columns · **\$1.63B** Value · **20** UBM Charts
- **Footer:** **Suneel Sai** · `github.com/sunilsai8247/fedex-logistics-scms-eda`

## Slide 2 — Business Context & 7 Research Questions *(0:30 – 0:50)*
- **Goal:** Pinpoint delivery bottlenecks, quantify mode cost vs. reliability trade-offs, and guide data-backed decisions.
- Covers all 7 architecture questions (`Managed By`, `Shipment Mode`, `Country`, `On-Time Frequency`, `PO Lead Time`, `Vendor INCO Term`, `Weight vs. Insurance`).

## Slide 3 — Data Quality Audit & Range Validation *(0:50 – 1:30)*
- **Visual:** Hidden Text Placeholders chart (Section 1) + `validate_scms_data()` table (Section 3)
- **0 duplicates**, **0 corrupt scheduled/delivered dates** (`2006-05-02` to `2015-12-31`)
- Embedded placeholders uncovered: `Weight` (`1,507` separate + `2,445` See ASN/DN), `Freight` (`1,442` included + `239` separate + `2,445` See ASN/DN), `PO Date` (`5,404` From RDC + `328` not captured), `Insurance` (`287` blanks)
- Strict range validation flags: `4` negative PO lead times, `3` negative recording lags, `5` weights `> 100,000 kg`, `1` zero weight

## Slide 4 — Overall SLA Performance & Growth *(1:30 – 2:10)*
- **Visual:** Chart 3 (Status + Delay variance) & Chart 6 / 17 (2006–2015 trend)
- **88.5%** On-Time or Early (`61.3%` exact on-time, `27.3%` early) vs. **11.5% Delayed** (`1,186` late; avg `21.4d`, median `12.0d`, max `192d`)
- Commodity value scaled **\$4.8M (2006) → \$255.9M peak (2014)**; delays peaked in **2011 (23.5%)**, recovered in **2012 (7.9%)**, ended at **11.8% (2015)**

## Slide 5 — Headline Discovery: `From RDC` = 78.2% of All Delays *(2:10 – 3:05)*
- **Visual:** Chart 10 (`INCO Term` & `Fulfill Via`) + Chart 16 (`Mode × Channel` interaction)
- **`From RDC`:** **17.2% late (927 / 1,186 delays = 78.2%)** vs. **`Direct Drop`: 5.3% late**
- `Direct Drop | Truck`: **1.2% late** vs. `From RDC | Truck`: **23.2% late** *(nearly 20× worse!)*
- Direct-drop INCO terms perform strongly (`CIP` 0.4%, `FCA` 1.0%, `EXW` 5.0%, `DDP` 8.0%)

## Slide 6 — Mode Trade-Offs & Country Delay Hotspots *(3:05 – 4:05)*
- **Visual:** Chart 8 (Mode stacked bar), Chart 9a (Plotly World Map), Chart 13 (\$/kg boxplot)
- **Mode Reliability (`p < 0.001`):** `Air` **9.6% late** (\$10.02/kg) · `Air Charter` **11.5% late** (\$4.43/kg) · `Truck` **16.1% late** (\$2.50/kg) · `Ocean` **17.5% late** (\$1.68/kg)
- **Highest Delay Rates (`n ≥ 100`):** **Congo, DRC (24.9%)**, **Mozambique (18.4%)**, **Zambia (15.8%)**, **Zimbabwe (14.3%)**
- **Highest Delay Volumes:** **Nigeria (142)**, **Côte d'Ivoire (134)**
- **Team Caveat:** `PMO - US` manages **99.4%** of shipments — field offices too small to rank fairly

## Slide 7 — Lead Time, Suppliers & Insurance Drivers *(4:05 – 4:50)*
- **Visual:** Chart 11 (Lead Time violin), Chart 12 (Weight/Value vs. Insurance), Chart 19 (Heatmap)
- Delayed orders carried **longer** scheduled lead times (median **108d** vs. **92d** on-time)
- Insurance scales with Weight (**`r = 0.62`**) but **Line Item Value is dominant (`r = 0.96`)**
- Top 5 Indian sites handle **64.5%** of shipments (`13.4%–17.6%` late); `MYLAN` (0.6%), `HETERO` (0.7%), `ABBVIE` (1.2%) lead on punctuality

## Slide 8 — Prioritized Recommendations & Close *(4:50 – 5:30)*
1. **Critical:** Re-engineer `From RDC` warehouse staging & dispatch handoffs
2. **High:** Build corridor playbooks for DRC, Mozambique, Zambia, Zimbabwe, Nigeria & Côte d'Ivoire
3. **High:** Shift heavy urgent cargo from `Air` (\$10.02/kg) to `Air Charter` (\$4.43/kg)
4. **Medium:** Benchmark punctual direct vendors & diversify manufacturing hubs
5. **Medium:** Enforce clean data capture & budget insurance from **cargo value**
- **Closing:** Thank you! — **Suneel Sai** · `github.com/sunilsai8247/fedex-logistics-scms-eda`
