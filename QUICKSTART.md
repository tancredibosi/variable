# Quick Start Guide 🚀

## First Time Setup

1. **Verify Installation**
   ```bash
   cd /Users/tancredilaif/Desktop/moneyTracker
   source venv/bin/activate
   ```

2. **Run the App**
   
   Option A - Using the script:
   ```bash
   ./run.sh
   ```
   
   Option B - Manual command:
   ```bash
   source venv/bin/activate
   streamlit run app.py
   ```

3. **Access the App**
   - The app will automatically open in your browser
   - If not, go to: http://localhost:8501

## Using the App

### Step 1: Upload Your File
1. Click "Browse files" in the sidebar
2. Select your bank statement (.xlsx or .csv)
3. The file `Movimenti_Conto_06122025.xlsx` is already in your folder!

### Step 2: Configure Settings (if needed)
- **Header rows to skip**: Default is 27 (should work for your bank)
- Adjust if you get errors

### Step 3: Add Your Assets (Optional)
In the sidebar, input your:
- Cash holdings
- Investments
- Savings accounts
- Other assets

This helps calculate your total net worth!

### Step 4: Explore Your Data
- View key metrics at the top
- Select different date ranges
- Explore interactive charts
- Filter transactions by category

### Step 5: Download Processed Data
- Click "Download Data" at the bottom
- Get a cleaned CSV with categories assigned

## Common Tasks

### Customizing Categories
See `CUSTOMIZATION.md` for detailed instructions on adding your own merchant keywords.

### Viewing Tax Payments
Scroll to "Tax & Freelance Overview" section to see:
- Gross income
- Tax payments (F24, etc.)
- Net income after taxes

### Analyzing Different Time Periods
Use the "Select Date Range" dropdown to view:
- All Time
- Last 30 Days
- Last 60 Days
- Last 90 Days
- This Month
- Custom dates

## Troubleshooting

### Problem: File won't load
**Solution**: 
- Try adjusting "Header rows to skip" (common values: 0, 20, 27, 30)
- Check if your file is truly a CSV or Excel format

### Problem: All transactions are "Uncategorized"
**Solution**: 
- Edit `data_processor.py` to add keywords specific to your merchants
- See `CUSTOMIZATION.md` for examples

### Problem: Numbers look wrong
**Solution**: 
- The app handles European number format (1.000,50)
- If issues persist, check your file's format

### Problem: App won't start
**Solution**:
```bash
cd /Users/tancredilaif/Desktop/moneyTracker
source venv/bin/activate
pip install --upgrade -r requirements.txt
streamlit run app.py
```

## Tips for Best Results

### For Autonomous Workers
1. **Use flexible date ranges**: Since your income is irregular, use "Last 30 Days" instead of calendar months
2. **Monitor tax buffer**: Check the "Tax & Freelance Overview" regularly
3. **Track net income**: Focus on "Net After Tax" rather than gross

### For Regular Updates
1. Upload new files monthly
2. Update your manual assets regularly
3. Export data for record-keeping
4. Review category breakdown to identify spending patterns

### Privacy Note
All processing happens locally on your device. Your financial data never leaves your computer unless you:
- Deploy the app to the cloud
- Download and share the exported CSV

## Keyboard Shortcuts

- `Ctrl + R` (or `⌘ + R`): Refresh the app
- `Ctrl + C` in terminal: Stop the app

## Next Steps

1. **Test with your file**: Upload `Movimenti_Conto_06122025.xlsx`
2. **Review categories**: Check if transactions are categorized correctly
3. **Customize**: Add your own merchant keywords
4. **Deploy** (optional): Host on Streamlit Cloud for access from anywhere

## Need Help?

- Check `README.md` for full documentation
- See `CUSTOMIZATION.md` for customization guide
- Review code comments in `app.py` and `data_processor.py`

---

**Ready to track your money?** Run `./run.sh` and get started! 💰
