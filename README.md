# Uber Fare Analysis

## Overview
This project analyzes Uber ride data using Python, Pandas, NumPy, and Matplotlib.

The analysis focuses on:
- Data cleaning and preprocessing
- Distance calculation using the Haversine formula
- Relationship between trip distance and fare amount
- Peak ride hours throughout the day

## Dataset
The dataset contains Uber trip records with:
- Pickup and dropoff coordinates
- Pickup datetime
- Fare amount

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib

## Data Cleaning
The following preprocessing steps were performed:
- Removed unnecessary columns
- Removed missing values
- Converted pickup datetime to datetime format
- Removed invalid fare amounts
- Calculated trip distance using latitude and longitude
- Filtered unrealistic trip distances

## Visualizations

### Fare vs Distance
Shows the relationship between trip distance and fare amount.

### Peak Hour Analysis
Displays the number of rides taken during each hour of the day.

## Project Structure

uber-fare-analysis/
│
├── uber_fare_analysis.py
├── README.md

## Future Improvements
- Fare prediction using machine learning
- Geographic ride visualization
- Time-series demand analysis
- Outlier detection

## Sample Output

### Fare vs Distance

![Fare vs Distance](fare_vs_distance.png)

### Peak Hour Analysis

![Peak Hour Analysis](peak_hour_analysis.png)