# Customization Guide

## Adding Your Own Categories

The app automatically categorizes transactions based on keywords in the transaction descriptions. You can easily customize these categories to match your spending patterns.

### How to Add Custom Categories

Edit the `categorize_transaction()` function in `data_processor.py`:

```python
def categorize_transaction(row):
    desc = str(row.get('Descrizione', '')).upper()
    desc_ext = str(row.get('Descrizione estesa', '')).upper()
    amount = row.get('Amount', 0)
    
    full_desc = f"{desc} {desc_ext}"
    
    # Add your custom category here:
    if any(keyword in full_desc for keyword in ['YOUR_MERCHANT', 'ANOTHER_STORE']):
        return 'Your Custom Category'
    
    # ... rest of the function
```

### Example Customizations

#### Adding Gym/Fitness Category
```python
# Fitness & Gym
if any(keyword in full_desc for keyword in ['PALESTRA', 'GYM', 'FITNESS', 
                                              'MCFIT', 'VIRGIN ACTIVE']):
    return 'Fitness'
```

#### Adding Pet Expenses
```python
# Pets
if any(keyword in full_desc for keyword in ['VETERINARIO', 'PET STORE', 
                                              'ARCAPLANET', 'ZOOPLUS']):
    return 'Pets'
```

#### Adding Streaming Services
```python
# Subscriptions & Streaming
if any(keyword in full_desc for keyword in ['NETFLIX', 'SPOTIFY', 'DISNEY',
                                              'AMAZON PRIME', 'HBO']):
    return 'Subscriptions'
```

### Pre-configured Categories

The app comes with these categories already configured:

- **Income**: Automatic for positive amounts (BONIFICO, ACCREDITO)
- **Taxes**: F24, AGENZIA ENTRATE, TRIBUTI
- **Groceries**: CONAD, ESSELUNGA, COOP, CARREFOUR, LIDL, etc.
- **Restaurants**: RISTORANTE, BAR, PIZZERIA, MCDONALD'S, etc.
- **Shopping**: TEZENIS, ZARA, H&M, INTIMISSIMI, etc.
- **Transport**: CARBURANTE, BENZINA, ENI, TRENITALIA, UBER, etc.
- **Utilities**: ENEL, VODAFONE, TIM, WIND, FASTWEB
- **Healthcare**: FARMACIA, PHARMACY, MEDICO, OSPEDALE
- **Entertainment**: CINEMA, NETFLIX, SPOTIFY, TEATRO
- **Cash Withdrawal**: PRELIEVO, ATM, BANCOMAT
- **Bank Fees**: COMMISSIONI, SPESE, CANONE
- **Other Expenses**: Generic POS payments
- **Uncategorized**: Anything that doesn't match

### Tips for Effective Categorization

1. **Check Your Transactions**: Look at the "Transaction Details" table in the app to see how merchants appear in your statements

2. **Use Uppercase**: Always use uppercase keywords (e.g., 'CONAD' not 'Conad')

3. **Be Specific**: Add the exact merchant names that appear in your statements

4. **Test Incrementally**: Add a few keywords, test with your file, then add more

5. **Order Matters**: More specific categories should come before generic ones in the code

### Adjusting Header Skip Rows

If your bank statement format is different:

1. Open your CSV/Excel file
2. Count how many rows before the actual data starts
3. In the app sidebar, adjust "Header rows to skip"
4. Common values: 0, 20, 27, 30

### Changing Number Format

The app handles both:
- European format: `1.000,50` (thousands: dot, decimal: comma)
- US format: `1,000.50` (thousands: comma, decimal: dot)

If you have issues, check the `clean_italian_number()` function in `data_processor.py`.

### Date Range Presets

You can modify the date range options in `get_date_range_options()` function in `data_processor.py`:

```python
options = {
    'All Time': (min_date, max_date),
    'Last 30 Days': (max_date - timedelta(days=30), max_date),
    'Last 60 Days': (max_date - timedelta(days=60), max_date),
    'Current Quarter': (...),  # Add your own
    'Last Quarter': (...),     # Add your own
}
```

### Freelancer-Specific Customizations

#### Automatic Invoice Detection
```python
# Income from invoices
if amount > 0 and ('BONIFICO' in desc or 'ACCREDITO' in desc):
    if amount > 1000:  # Adjust threshold for your invoices
        return 'Client Payment'
    return 'Other Income'
```

#### Tax Payment Categories
```python
# Separate tax types
if 'F24' in full_desc:
    if 'INPS' in full_desc:
        return 'Tax - Social Security'
    elif 'IVA' in full_desc:
        return 'Tax - VAT'
    else:
        return 'Tax - Income'
```

### Need Help?

1. Check your bank statement format
2. Look at the `Descrizione` and `Descrizione estesa` columns
3. Add the exact keywords that appear in your transactions
4. Restart the app to see changes

### Pro Tip

Create a copy of `data_processor.py` as `data_processor_backup.py` before making changes, so you can always revert if something breaks!
