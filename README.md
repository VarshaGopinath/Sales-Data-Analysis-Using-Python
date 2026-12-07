# Sales Data Analysis Using Python

A Python project that analyzes a sales dataset to identify monthly trends, top-selling products, and sales by city.

## Features
- Imports and combines multiple CSV files from `data/`
- Cleans duplicate rows and handles missing values
- Converts dates and numeric columns into usable data types
- Calculates monthly sales totals
- Identifies top-selling products and units sold
- Compares sales across cities
- Saves summary CSV files and Matplotlib charts

## Tools
Python 3, Pandas, NumPy, Matplotlib

## Project structure
```text
sales_data_analysis_project/
├── data/
│   ├── sales_jan_jun.csv
│   └── sales_jul_dec.csv
├── outputs/
├── main.py
├── requirements.txt
└── README.md
```

## Run the project
1. Install Python 3.
2. Open this folder in VS Code.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run:
   ```bash
   python main.py
   ```

The generated reports and charts will be saved in the `outputs/` folder.

## Dataset note
The included CSV files contain illustrative sample sales records created for this project. They are not real company or customer data. You can replace them with an approved dataset that has the same column names.

## Columns used
`Order_ID`, `Date`, `City`, `Product`, `Quantity`, `Unit_Price`, `Sales`

## Data-cleaning assumptions
- Missing City and Product values are filled using the most frequent value.
- Missing Quantity and Unit_Price values are filled using the median.
- Sales is recalculated as Quantity × Unit_Price.
- Rows with invalid dates or non-positive quantities are excluded.

## Author
G. Varsha
