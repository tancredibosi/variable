# Money Tracker 💰

A Python-based web application for tracking personal finances, designed specifically for autonomous workers with variable income.

## Features

### 📊 Core Analytics
- **Income & Expense Tracking**: Automatic categorization of transactions
- **Savings Rate**: Calculate how much you're saving each month
- **Daily Burn Rate**: Monitor your daily spending patterns
- **Category Breakdown**: Visual breakdown of where your money goes

### 💼 Freelancer-Focused
- **Variable Income Support**: Track irregular income patterns
- **Tax Monitoring**: Dedicated tracking for tax payments (F24, Agenzia Entrate)
- **Net vs Gross Income**: See your income before and after taxes
- **Flexible Date Ranges**: View data by custom periods, not just calendar months

### 🎨 Interactive Visualizations
- Balance trend over time
- Spending by category (pie chart)
- Daily expense patterns
- Income vs expense comparison
- Asset allocation overview

### 🏦 Asset Management
- Manual input for tracking:
  - Cash holdings
  - Investments
  - Savings accounts
  - Other assets
- Net worth calculation

## Installation

1. **Clone or download this repository**

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install streamlit pandas plotly openpyxl
```

## Usage

1. **Start the application**:
```bash
streamlit run app.py
```

2. **Access the web interface**:
   - The app will automatically open in your browser at `http://localhost:8501`
   - If it doesn't open automatically, navigate to the URL shown in the terminal

3. **Upload your bank statement**:
   - Supported formats: CSV, XLSX, XLS
   - The app is configured for Italian bank statements (specifically designed for the format with headers at row 27)

4. **Customize settings**:
   - Adjust "Header rows to skip" if your bank format is different
   - Add your manual assets in the sidebar
   - Select date ranges for analysis

5. **Explore your data**:
   - View key metrics (income, expenses, savings rate, net worth)
   - Interact with visualizations
   - Filter transactions by category, type, or amount
   - Download processed data

## File Format Requirements

The app is designed for Italian bank statements with this structure:

- **Header information**: First ~27 rows (configurable)
- **Required columns**:
  - `Data contabile` (Booking date)
  - `Descrizione` (Description)
  - `Descrizione estesa` (Extended description)
  - `Accrediti` (Credits/Income)
  - `Addebiti` (Debits/Expenses)

- **Number format**: European format (e.g., 1.000,50)

## Customization

### Adding Custom Categories

Edit the `categorize_transaction()` function in `data_processor.py` to add your own merchant keywords:

```python
def categorize_transaction(row):
    # Add your custom keywords here
    if any(keyword in full_desc for keyword in ['YOUR_MERCHANT', 'ANOTHER_STORE']):
        return 'Your Category'
    # ... rest of the function
```

### Adjusting Skip Rows

If your bank statement has a different format, adjust the "Header rows to skip" value in the sidebar, or change the default in `app.py`:

```python
skip_rows = st.number_input(
    "Header rows to skip",
    value=27,  # Change this default value
    ...
)
```

## Deployment

### Deploy to Streamlit Cloud (Free)

1. Push your code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub account
4. Select your repository and branch
5. Set the main file path to `app.py`
6. Click "Deploy"

Your app will be live with a public URL and HTTPS secured!

## Project Structure

```
moneyTracker/
├── app.py                 # Main Streamlit application
├── data_processor.py      # Data cleaning and processing logic
├── requirements.txt       # Python dependencies
├── .gitignore            # Git ignore rules
└── README.md             # This file
```

## Technical Details

- **Language**: Python 3.10+
- **Framework**: Streamlit
- **Data Processing**: Pandas
- **Visualizations**: Plotly
- **Excel Support**: openpyxl

## Privacy

All data processing happens locally on your device (or on your Streamlit Cloud instance if you deploy it). No data is sent to external servers unless you deploy the app publicly.

## Tips for Autonomous Workers

1. **Use Date Range Selector**: Since your income arrives irregularly, use "Last 30 Days" or custom ranges instead of calendar months
2. **Monitor Tax Payments**: The app automatically categorizes F24 payments - use the "Tax & Freelance Overview" section
3. **Track Net Income**: Compare "Gross Income" vs "Net After Tax" to understand your real earnings
4. **Asset Input**: Update your assets regularly to track your overall financial health, not just monthly cash flow

## Troubleshooting

**Problem**: File won't load
- **Solution**: Adjust the "Header rows to skip" setting - your bank might have a different format

**Problem**: Categories are all "Uncategorized"
- **Solution**: Edit `data_processor.py` to add keywords specific to your merchants

**Problem**: Numbers look wrong
- **Solution**: The app handles both comma and dot decimal separators - if issues persist, check your file's number format

## Future Enhancements

- Database storage (SQLite) for multi-month history
- Budget setting and alerts
- Recurring transaction detection
- Export reports to PDF
- Multi-currency support
- Invoice tracking for freelancers

## License

This project is open source and available for personal use.

## Support

For issues or questions, please review the code comments in `app.py` and `data_processor.py`, or modify the categorization logic to suit your needs.
