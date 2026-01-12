# Dashboard Kit

A simple Streamlit dashboard to visualize YouTube channel metrics from `example_data.csv`.

<img src="/images/app-screenshoot.png">

---

## 🚀 Description
The application reads data from `example_data.csv`, aggregates it by time frame (Daily / Weekly / Monthly / Quarterly), and displays metrics: Subscribers, Views, Watch Hours, Likes, Comments, Shares along with corresponding charts.


## 🔧 Requirements
- Python 3.10+ (recommended)
- Windows / macOS / Linux
- Libraries listed in `requirements.txt` (if present) or at minimum: `streamlit`, `pandas`


## 📦 Installation
1. Open a terminal and create a virtual environment (recommended):

```powershell
python -m venv venv
venv\Scripts\activate
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

> If `requirements.txt` is missing, install the minimum required packages:

```powershell
pip install streamlit pandas
```


## ▶️ Running the app
From the project folder, run:

```powershell
python -m streamlit run main.py
```

After running, Streamlit will usually open the app at `http://localhost:8501` (or the address shown in the terminal).


## ⚙️ Quick usage
- Use the sidebar to select **Start date / End date**, **time frame** (Daily/Weekly/Monthly/Quarterly), and **chart type** (Bar/Area/Line).
- Key metrics are shown under **All-Time Statistics** and **Selected Duration**.
- Use the `See DataFrame` expander to view the filtered data table.
