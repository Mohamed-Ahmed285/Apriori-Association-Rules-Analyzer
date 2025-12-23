#  Apriori Association Rules Analyzer

##  Project Description
This project is a **web-based application** that implements the **Apriori algorithm** to discover **frequent itemsets** and **association rules** from transaction data.  
It provides an interactive interface where users can control **minimum support** and **minimum confidence**, then visualize the results using tables, statistics, and charts.

---

##  Project Objectives
- Discover frequent itemsets using the Apriori algorithm
- Generate association rules
- Classify rules into strong and weak rules
- Visualize support counts using a bar chart
- Provide an interactive and user-friendly interface

---

##  Technologies Used

### Frontend
- HTML
- CSS
- JavaScript
- Chart.js

### Backend
- Python
- Flask

### Algorithm
- Apriori Algorithm (implemented in `mymain.py`)

---

##  How the System Works

1. The user enters **minimum support** and **minimum confidence** in the web interface.
2. JavaScript sends these values to the Flask backend using a POST request.
3. Flask receives the request and calls the `run_apriori()` function.
4. The Apriori algorithm processes the dataset and generates:
   - Frequent itemsets
   - Association rules
   - Support, confidence, and lift values
5. Flask returns the results as JSON.
6. JavaScript displays the results using:
   - Itemset cards
   - Rule cards (strong & weak)
   - Statistical summaries
   - A bar chart for support counts

---

##  Data Flow

```
User Input
   ↓
JavaScript (fetch API)
   ↓
Flask Backend (/run_apriori)
   ↓
Apriori Algorithm
   ↓
JSON Response
   ↓
Frontend Visualization (Tables & Charts)
```

---

##  Visualization
- Displays the **Top 15 Frequent Itemsets**
- X-axis: Itemsets
- Y-axis: Support Count
- Built using **Chart.js**
- Responsive and interactive

---

##  Project Structure

```
project/
│
├── app.py              # Flask application
├── mymain.py           # Apriori algorithm implementation
├── templates/
│   └── index.html      # Frontend interface
├── static/
│   └── styles.css      # Styling
├── README.md           # Project documentation
```

---

##  How to Run the Project

1. Install required packages:
```bash
pip install flask
```

2. Run the Flask application:
```bash
python app.py
```

3. Open your browser and go to:
```
http://127.0.0.1:5000/
```

---

##  Future Improvements
- Upload datasets (CSV files)
- Export results as CSV or PDF
- Add confidence and lift charts
- Optimize performance for large datasets

---

##  Author
**Mohamed Abdelghani**  
Apriori Association Rules Analyzer
