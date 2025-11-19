# Train Delay Analysis & Prediction Dashboard (TARDIS project)

## Overview

This project presents an end-to-end data analysis and prediction solution for train delays, using a real dataset based on the SNCF. The workflow covers all steps from data exploration and cleaning, through insightful visualizations, to predictive modeling. The final product is an interactive Streamlit dashboard that enables users to explore patterns in the data and make real-time predictions of train delay percentages.

---

## Table of Contents

- [Approach](#approach)
  - [1. Data Exploration & Cleaning](#1-data-exploration--cleaning)
  - [2. Data Visualization](#2-data-visualization)
  - [3. Predictive Modeling](#3-predictive-modeling)
  - [4. Dashboard Development](#4-dashboard-development)
- [Installation](#installation)
- [Usage](#usage)
  - [Dashboard Usage Guide](#dashboard-usage-guide)
- [Authors](#authors)
- [License](#license)

---

## Approach

### 1. Data Exploration & Cleaning

- **Load and inspect the dataset:**  
  The raw train delay data was loaded and basic statistics were reviewed to assess its structure and quality.
- **Handle missing values and remove duplicates:**  
  Missing data was addressed using imputation or row removal as appropriate; duplicate entries were dropped.
- **Convert columns to appropriate data types:**  
  Dates, times, and categorical columns were converted to suitable types for analysis and modeling.
- **Feature engineering:**  
  New variables were derived (e.g., total percentage delay, binary indicators for services/stations) to enrich the dataset and support downstream tasks.

### 2. Data Visualization

- **Summary statistics:**  
  Generated for key variables to understand trends and outliers.
- **Delay distribution plots:**  
  Histograms and boxplots reveal the distribution of delays and highlight common delay durations.
- **Station/time comparisons:**  
  Visualizations compare delays across departure stations and times of day.
- **Correlation heatmaps:**  
  Heatmaps provide insight into the relationships between various delay factors.

### 3. Predictive Modeling

- **Feature selection:**  
  Chose relevant features (e.g., station, service type, counts of delayed/cancelled trains) for training.
- **Model training:**  
  Several algorithms were evaluated, including Linear Regression, Decision Tree, and Random Forest.  
  **Decision Tree** was selected as the best performer for this case.
- **Model evaluation & tuning:**  
  Performance was measured using metrics such as RMSE and R². Hyperparameters were tuned to optimize model accuracy.
- **Model selection:**  
  The best-performing model was integrated into the dashboard for real-time predictions.

### 4. Dashboard Development

- **Visualizations:**  
  Implemented interactive charts for delay distributions, station analysis, and correlation heatmaps.
- **Summary statistics:**  
  Displayed key metrics such as average delays and cancellation rates.
- **Predictive integration:**  
  The trained model was integrated for real-time percentage delay predictions based on user input.
- **Interactivity:**  
  Users can select stations, services, and key features to explore or predict outcomes.
- **Deployment & documentation:**  
  The dashboard is delivered as a Streamlit app with comprehensive usage instructions.

---

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/<your-username>/<your-repo>.git
   cd <your-repo>
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Download or place your dataset and model files**  
   Make sure your CSV dataset (dataset.csv) is in the project directory.

---

## Usage

### Running the Dashboard
Make sure to click on "Run All" in the `tardis_eda.ipynb` file, then "Run All" in the `tardis_model.ipynb` file, this will create the necessary files to run the dashboard

Start the Streamlit app by running:
```bash
streamlit run tardis_dashboard.py
```

The dashboard will open in your default web browser.

---

### Dashboard Usage Guide

# Train Delay Dashboard – Usage Guide

Welcome to the **Train Delay Dashboard**!  
This interactive dashboard is designed to help you explore, analyze, and predict train delays using real data. Below, you'll find instructions for each section of the dashboard.

---

## Getting Started

1. **Launch the Dashboard**  
   Run the app by executing:
   ```
   streamlit run tardis_dashboard.py
   ```
   in your project directory.

2. **Navigation**  
   Use the **sidebar** on the left to move between sections:
   - Introduction
   - Delay Distribution
   - Station-Level Analysis
   - Correlation Heatmaps
   - Real-Time Prediction

---

## Section Descriptions

### 1. Introduction

- **Purpose:**  
  Provides an overview of the dashboard’s features and guidance on navigation.
- **Usage:**  
  Simply read the introduction to understand what insights you can gain.

---

### 2. Delay Distribution

- **Purpose:**  
  Visualize how train delays are distributed across the dataset.
- **How to Use:**
  1. **Select Delay Type:**  
     Choose from:
     - Total Percentage Delay
     - Average Delay at Arrival
     - Average Delay at Departure
  2. **Filter by Station (Optional):**  
     Select one or more departure stations to focus the analysis.
  3. **View Visualizations:**  
     - A histogram (distribution plot)
     - A boxplot (summary of delay spread)

---

### 3. Station-Level Analysis

- **Purpose:**  
  Analyze performance and cancellation rates for each station.
- **How to Use:**
  - View the summary table for each station’s average delay and cancellation stats.
  - Examine the bar chart for the top 15 stations with the highest average delays.

---

### 4. Correlation Heatmaps

- **Purpose:**  
  Explore correlations between various delay factors.
- **How to Use:**
  - Review the heatmap to see which factors are most related to each other (e.g., infrastructure, traffic management, passenger handling).

---

### 5. Real-Time Prediction

- **Purpose:**  
  Predict the **total percentage delay** for a train scenario you specify.
- **How to Use:**
  1. **Input Features:**  
     Fill in the details for:
     - Service type (national/international)
     - Departure station
     - Number of scheduled/cancelled trains
     - Number of delayed trains (at departure and arrival)
     - Average delay at departure
     - Average delay > 15 min (for flights competition)
  2. **Click "Predict Total Percentage Delay":**  
     The dashboard will display the predicted value as a percentage.

---

## Additional Notes

- **Requirements:**  
  - Python environment with required dependencies (see `requirements.txt`)
  - Streamlit installed

---

## Authors

* **Jad BGHIEL** ([GitHub](https://github.com/JadBghiel) / [LinkedIn](https://www.linkedin.com/in/jadbghiel/))

## License

This project is licensed under the GNU Public License version 3.0 - see the [LICENSE](https://www.gnu.org/licenses/gpl-3.0.html) file for details.
