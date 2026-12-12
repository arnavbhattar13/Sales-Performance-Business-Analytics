# Sales Performance & Business Analytics
Analyse revenue, profit, product performance, regional performance and monthly trends.

## Run
```powershell
cd 02_Sales_Business_Analytics
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python analysis.py
```
The script creates `data/sales_with_metrics.csv`.

## Power BI dashboard
1. Open Power BI Desktop → Get Data → Text/CSV.
2. Select `data/sales_with_metrics.csv`.
3. Create KPI cards for Revenue, Profit and Profit Margin.
4. Add a clustered bar chart: Region vs Revenue.
5. Add a bar chart: Product vs Revenue.
6. Add a line chart: Month vs Revenue.
7. Add slicers for Region and Category.

All records are sample portfolio data, not real company sales.
