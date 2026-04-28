# OptiValue AI ⚽

### Player Recruitment Intelligence Dashboard

---

## 📌 Project Overview

**OptiValue AI** is an interactive data science dashboard designed to support football recruitment decisions.

The goal is to identify **undervalued players** by combining:

* Current performance
* Future potential
* Market value
* Risk factors (age and development)

👉 The project simulates a **real-world decision-support system used in professional scouting departments**.

---

## 🚀 Key Features

* Interactive Streamlit dashboard

* Custom **Value Score (0–100)**

* Player filtering by:

  * Position
  * Age
  * Overall rating
  * Potential
  * Market value

* Visual outputs:

  * Top 10 undervalued players
  * Interactive charts (Plotly)
  * Scouting Player Card
  * Player similarity engine
  * Automated insights

---

## 📊 Dashboard Preview

### Overview

![Dashboard Overview](reports/dashboard_overview.png)

---

### Player Profile Radar

![Player Radar](reports/chart_radar.png)

---

### Player Similarity Analysis

![Player Similarity](reports/player_similarity.png)

---

## ⚙️ How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/your-username/optivalue-ai.git
cd optivalue-ai
```

---

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 3. Add the dataset

Place the FIFA 23 dataset here:

```
data/raw/players_fifa23.csv
```

---

### 4. Run the dashboard

```bash
python -m streamlit run app/streamlit_app.py
```

---

### 5. Open in browser

```
http://localhost:8501
```

---

## 🧩 Methodology

The project follows a structured data science pipeline:

1. **Data Collection**

   * FIFA 23 dataset

2. **Data Cleaning**

   * Handling missing and inconsistent values

3. **Feature Engineering**

   * Growth calculation
   * Market value normalization
   * Risk indicators

4. **Scoring Model**

   * Weighted combination of:

     * Performance (Overall)
     * Potential
     * Growth

   * Adjusted for:

     * Market value
     * Age risk
     * Development risk
     * **Position-specific weights (real scouting logic)**

5. **Normalization**

   * Final score scaled from **0 to 100**

6. **Visualization**

   * Interactive dashboard with filters and insights

---

## 🧠 Value Score Logic

The model combines:

* **Overall** → current player quality
* **Potential** → future ceiling
* **Growth** → development margin
* **Market Value** → financial accessibility
* **Age Penalty** → aging risk
* **Risk Factor** → development uncertainty
* **Position-based weighting** → role-specific evaluation

👉 The goal is not to find the cheapest players, but to identify the **best value opportunities**.

---

## 🎯 System Output

The dashboard provides:

* 📋 Shortlists of players
* 📈 Data-driven rankings
* 📊 Interactive visual analysis
* 🧾 Scouting player cards
* 🔍 Player similarity analysis
* 💡 Automated insights

---

## 🏟️ Real-World Use Case

A football club could use this system to:

* Identify undervalued players within budget constraints
* Filter candidates by role and performance level
* Compare players based on value vs performance
* Find similar player profiles for scouting replacement
* Support recruitment decisions with data-driven insights

👉 The tool acts as a **first-layer filtering system**, reducing the search space before detailed scouting analysis.

---

## ⚠️ Model Limitations

This project uses FIFA 23 data, which is useful for prototyping but does not fully represent real-world conditions.

Key limitations include:

* No real match event data (passes, shots, xG, etc.)
* No injury history or availability metrics
* No contract or salary data
* No tactical or team fit evaluation
* Simplified risk modeling

👉 The model should be interpreted as a **decision-support tool**, not a fully automated recruitment system.

---

## 🔮 Future Improvements

* Position-specific scoring refinement
* Integration with real match event data
* Advanced player similarity models
* Injury and availability analysis
* Tactical fit modeling
* Salary and contract optimization
* Recruitment budget optimization
* Machine learning prediction models
* Automated scouting reports (PDF)
* Online deployment

---

## 💼 Business Value

This project demonstrates how data science can support decision-making in:

* ⚽ Football scouting
* 💰 Asset evaluation
* 📊 Decision intelligence
* 🧠 Talent identification

👉 The same framework can be applied to finance, HR and strategic decision systems.

---

## 👤 Author

**Kevin Cecchini**

Data Science · Sports Analytics · Decision Intelligence


