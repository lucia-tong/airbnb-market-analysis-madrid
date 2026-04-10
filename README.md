# Airbnb Madrid Price EDA: Identifying the Optimal Market Segment

A Python-based exploratory data analysis (EDA) tool designed to scan the Madrid short-term rental market. It identifies competitive pricing ranges for new hosts by automating the filtering and analysis of raw data.

## Key Features

* Data Integration: Loads and merges five distinct datasets (Conditions, Host, Location, Property, and Reviews).
  
* Automated Pipeline: Cleans missing values and applies target segment filters:
     - Price: €50 – €200
     - Capacity: 1–2 bedrooms
     - Availability: Minimum stay ≤ 7 nights
       
* Business Insights: The analysis answers critical strategic questions:
     - What is the median market price for similar properties?
     - Which neighborhoods are the most and least expensive within this segment?
     - Does the cancellation policy correlate with higher pricing?
     - Which amenities are associated with premium price points?

## Project Structure

```
airbnb-market-analysis-madrid/
├── data/
│   └── (Archivos .parquet)          # Raw data
├── airbnb-market-analysis-madrid.ipynb     # EDA
├── airbnb-market-analysis.pptx      # Results Presentation
├── generate_data.py                 # Mock data generation script
└── requirements.txt                 

```


## Installation & Usage

```
pip install -r requirements.txt
python run.py
```

Run with mock data (if real data is unavailable):

```
python generate_data.py
python run.py
```

Output: The script generates four analytical charts saved as .png files: plot_price_distribution.png, plot_price_neighborhood.png, plot_cancellation_policy.png, and plot_amenities.png.

## Key Metrics & Findings

* Dataset Size: 21,020 total properties.

* Marget Segment: 9,096 properties identified.

* Global Median Price: €65/night.

* Segment Median Price (€50–200): €79/night.

* Segment Mean Price: €88.72/night.

* Superhost Presence: 24.2% within the segment.

* Average Review Rating: 92.5 / 100.

* Most Expensive Neighborhood (Median): Moncloa - Aravaca.

* Most Affordable Neighborhood (Median): Puente de Vallecas.

## Tech Stack

Pandas · Pyarrow · Matplotlib · Seaborn · Numpy
