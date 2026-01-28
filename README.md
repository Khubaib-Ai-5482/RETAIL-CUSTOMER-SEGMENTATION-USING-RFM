# Retail Customer Segmentation using RFM Analysis

This project performs **RFM (Recency, Frequency, Monetary) analysis** to segment retail customers and provide personalized recommendations. It includes data cleaning, RFM calculation, segmentation, recommendation generation, and visualization.

---

## 📌 Project Objective

To analyze customer purchasing behavior and segment customers into meaningful categories such as Loyal, High-Spender, Churned, and Low-Value. Each segment is linked to actionable business recommendations.

---

## 🛠️ Tools & Libraries

* **Python**
* **Pandas** – data cleaning and aggregation
* **Matplotlib** – plotting
* **Seaborn** – statistical visualization

---

## 📂 Dataset

**Input File:** `cleaned_retail_data.csv`

### Key Columns

* `CustomerID`
* `InvoiceNo`
* `InvoiceDate`
* `Quantity`
* `UnitPrice`
* Optional: `TotalPrice` (if not present, calculated as `Quantity * UnitPrice`)

---

## 🔄 Project Workflow

### 1. Data Cleaning

* Checked for null values and duplicates
* Removed duplicates
* Converted `InvoiceDate` to datetime
* Calculated `TotalPrice` if not present

---

### 2. RFM Metrics Calculation

* **Recency:** Days since last purchase
* **Frequency:** Number of purchases
* **Monetary:** Total spend

---

### 3. RFM Scoring

* Each metric scored into quartiles (1-4)
* Combined into `RFM_Score`

### 4. Customer Segmentation

Defined segments based on RFM scores:

* **Loyal:** High Frequency & High Recency
* **High-Spender:** Low Frequency & High Recency
* **Churned:** Low Frequency & Low Recency
* **Low-Value:** Others

---

### 5. Recommendation Engine

* Each segment is assigned a recommendation:

  * Loyal → Offer Loyalty Discount
  * High-Spender → Upsell Premium Products
  * Churned → Send Retention Campaign
  * Low-Value → Engage with Promotions

---

### 6. Visualization

* **Scatter plot:** Recency vs Frequency by segment
* **Boxplot:** Monetary distribution per segment

---

### 7. Output

* Segmented dataset with `RFM_Score`, `Segment`, and `Recommendation`
* Visual insights for marketing strategy

---

## 🚀 How to Run

1. Clone the repository
2. Install dependencies:

   ```bash
   pip install pandas matplotlib seaborn
   ```
3. Place `cleaned_retail_data.csv` in the project directory
4. Run the Python script

---

## 📌 Use Cases

* Targeted marketing campaigns
* Customer retention strategies
* Personalized recommendations
* Portfolio project demonstrating customer analytics

---

## 👤 Author

**Khubaib**
Data Analyst | Data Scientist | Customer Analytics Enthusiast

---

## ⭐ Notes

* RFM scoring helps identify valuable customers
* Segmentation enables business decisions based on purchasing behavior
* Can be extended with predictive CLV models or advanced clustering techniques

---

If you find this project useful, feel free to ⭐ the repository and extend it with more advanced analytics.
