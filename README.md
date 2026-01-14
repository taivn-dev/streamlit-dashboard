# Dashboard Kit

A simple Streamlit dashboard to visualize YouTube channel metrics from `example_data.csv`.

<img src="/images/app-screenshoot.png">

---

## 🚀 Description
The application reads data from `example_data.csv`, aggregates it by time frame (Daily / Weekly / Monthly / Quarterly), and displays metrics: Subscribers, Views, Watch Hours, Likes, Comments, Shares along with corresponding charts.

## ✨ Features
- **Data filtering & date range selection** — Quickly narrow results by start/end date and choose a timeframe (Daily/Weekly/Monthly/Quarterly) for aggregation.
- **Multiple chart types** — Visualize metrics with interactive **Bar**, **Line**, or **Area** charts and inspect values using hover tooltips.
- **Key metrics summary** — View All-Time and Selected Duration summaries for Subscribers, Views, Watch Hours, Likes, Comments, and Shares.
- **Comparison & growth rates** — Compare different periods and see percentage growth to identify trends and spikes.
- **Export & view raw data** — Use the **See DataFrame** expander to inspect filtered rows; you can copy or export data from there and import your own CSV files with the same columns.
- **Customizable & extensible** — The app is built with `pandas` and `streamlit`, making it easy to add new metrics, custom aggregations, or visual components by editing `main.py`.
- **Responsive & interactive UI** — Sidebar controls and chart interactivity make exploration fast; caching is used where helpful to speed up repeated queries.
- **Sample data included** — `example_data.csv` provides a template for the expected columns and formats so you can get started quickly.

> Note: The CSV should include at minimum a date column (ISO format `YYYY-MM-DD`) and numeric columns for the metrics you want to visualize (e.g., `subscribers`, `views`, `watch_hours`, `likes`, `comments`, `shares`).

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
