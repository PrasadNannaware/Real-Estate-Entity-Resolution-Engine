# 🏠 Real Estate Entity Resolution Engine

**Detecting duplicate property listings without unique IDs using Fuzzy Logic & Python.**

### 📊 Project Overview
In the real estate market, data comes from multiple sources (MagicBricks, 99Acres, offline brokers). This leads to massive duplication (e.g., *"2BHK, MG Road"* vs *"2 Bed Apt, M.G. Rd"*), causing wasted marketing spend and inaccurate analytics.

This project implements an **Entity Resolution** algorithm that identifies these hidden duplicates with **92%+ accuracy**.

---

### 🚀 Key Results
* **Data Processed:** 2,000 Property Listings (Simulated "Dirty" Data)
* **Duplicates Found:** 282 (approx. 15% of database)
* **Estimated Savings:** **₹1.41 Lakhs** (assuming ₹500/listing marketing cost)
* **Algorithm Confidence:** ~92% Average Match Score

### 🛠️ Tech Stack
* **Python:** Pandas, NumPy
* **Fuzzy Logic:** `rapidfuzz` (Levenshtein Distance)
* **Blocking Strategy:** Optimized query performance by blocking based on Price (+/- 10% variance).
* **Visualization:** Power BI (for Executive Dashboard)

---

### 🧩 How It Works
1.  **Data Ingestion:** Loads raw "messy" data containing typos, abbreviations, and inconsistent casing.
2.  **Blocking:** Instead of comparing every row to every row ($N^2$ complexity), the script filters candidates by price range first.
3.  **Fuzzy Matching:** Uses **Token Sort Ratio** to compare address strings (handling "Road" vs "Rd" automatically).
4.  **Scoring:** Pairs with a similarity score > 80 are flagged as "High Confidence Duplicates."

### 📈 Dashboard Evidence
*(See `Dashboard_Evidence.jpg` in the file list)*
![Dashboard Screenshot](Dashboard_Evidence.jpg)

### 💻 How to Run
1.  Clone the repository.
2.  Install dependencies:<img width="1264" height="710" alt="Dashboard_Evidence jpg" src="https://github.com/user-attachments/assets/ff74dbaf-83d6-4d0c-b187-3dab0117fb04" />
