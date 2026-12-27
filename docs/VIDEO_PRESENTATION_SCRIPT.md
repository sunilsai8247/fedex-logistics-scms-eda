# Video Presentation Script (5–6 Minutes)

**Presenter:** Suneel Sai  
**Repository:** `https://github.com/sunilsai8247/fedex-logistics-scms-eda`

---

### 1. Opening & Business Context *(0:00 – 0:30)*
> "Hello everyone, my name is **Suneel Sai**. Today I am presenting my Exploratory Data Analysis of the **SCMS Delivery History Dataset**, framed around **FedEx Logistics**. The dataset covers **10,324 global pharmaceutical shipments** across **33 columns** from **2006 to 2015**, representing **\$1.63 billion** in commodity value delivered to **43 countries**. My goal was to pinpoint delivery bottlenecks, evaluate cost-versus-reliability trade-offs, and turn those findings into prioritized recommendations."

### 2. Data Quality Audit & Range Validation *(0:30 – 1:15)*
> "Rather than running only a standard null check, I audited embedded domain placeholders and added strict range validation via `validate_scms_data()`. While `isna()` catches blanks in insurance and literal `'N/A'` in dosage and shipment mode, thousands of records hide status text inside numeric and date fields — including **2,445 consolidated `'See ASN/DN'` cross-references**, `'Weight Captured Separately'`, `'Freight Included in Commodity Cost'`, and **5,404 `'N/A - From RDC'`** entries. Range checks also flagged **4 negative PO lead times**, **3 negative recording lags**, and **5 extreme weights above 100,000 kg**. All raw columns were preserved and clean numeric, datetime, and KPI features were engineered without dropping valid shipments."

### 3. Overall SLA Performance & Growth *(1:15 – 2:00)*
> "Overall, **88.5% of shipments (9,138)** arrived on time or early — 61.3% exact on-time and 27.3% early. **11.5% (1,186 shipments)** were delayed, averaging **21.4 days late** (median 12 days, max **192 days**). Commodity value grew from **\$4.8 million in 2006** to a peak of **\$255.9 million in 2014**, while delay rates spiked to **23.5% in 2011**, recovered to **7.9% in 2012**, and settled at **11.8% in 2015**."

### 4. Headline Discovery: `From RDC` vs. `Direct Drop` *(2:00 – 3:00)*
> "Answering the INCO term and fulfillment question revealed our biggest operational lever. **`From RDC` shipments (`N/A - From RDC`)** represent 52% of volume yet generate **78.2% of all delays — 927 out of 1,186** — at a **17.2% delay rate**. By contrast, **`Direct Drop`** shipments average just **5.3% late** (`CIP` 0.4%, `FCA` 1.0%, `EXW` 5.0%, `DDP` 8.0%). Crossing channel with shipment mode proves the root cause: **`Direct Drop` truck shipments are only 1.2% late**, while **`From RDC` truck shipments are 23.2% late** — nearly twenty times worse! That shows upstream RDC staging and dispatch is the core bottleneck, not trucking itself."

### 5. Modes, Costs & Country Hotspots *(3:00 – 4:00)*
> "A Chi-Square test confirms shipment mode strongly impacts reliability (`p < 0.001`). **`Air`** is most reliable (**9.6% late**) at a median **\$10.02/kg** — roughly **6× `Ocean` (\$1.68/kg, 17.5% late)** and **4× `Truck` (\$2.50/kg, 16.1% late)**. **`Air Charter`** at **\$4.43/kg (11.5% late)** offers a compelling middle tier for heavy urgent loads. Among countries with at least 100 shipments, delay rates peak in **Congo, DRC (24.9%)**, **Mozambique (18.4%)**, **Zambia (15.8%)**, and **Zimbabwe (14.3%)**, while **Nigeria (142)** and **Côte d'Ivoire (134)** lead in raw delay count. Note that **`PMO - US` manages 99.4%** of shipments, so small field-office cohorts cannot be ranked fairly."

### 6. Lead Time & Insurance Drivers *(4:00 – 4:45)*
> "Two nuances stand out. First, delayed Direct Drop orders had **longer** scheduled lead times — median **108 days versus 92 days** on-time — showing generic buffer padding doesn't resolve bottlenecks. Second, heavier shipments do cost more to insure (**`r = 0.62`**), **but `Line Item Value` is almost linear with insurance (`r = 0.96`)**, meaning insurance budgets should be based on **cargo value** rather than weight alone."

### 7. Recommendations & Closing *(4:45 – 5:30)*
> "My five prioritized recommendations are: first, re-engineer **`From RDC`** warehouse staging and dispatch; second, deploy corridor playbooks in **DRC, Mozambique, Zambia, Zimbabwe, Nigeria, and Côte d'Ivoire**; third, shift heavy urgent loads to **`Air Charter`**; fourth, benchmark punctual direct vendors (`MYLAN`, `HETERO`, `ABBVIE`) while diversifying manufacturing hubs; and fifth, standardize weight, freight, and PO-date capture while budgeting insurance from cargo value. All code, dynamic insights, and charts are available in my GitHub repository. Thank you!"
