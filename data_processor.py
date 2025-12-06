import pandas as pd
from datetime import timedelta

def clean_italian_number(value):
    """
    Convert Italian number format to float.
    Italian format: 1.000,50 (thousands separator: dot, decimal: comma)
    English format: 1,000.50 (thousands separator: comma, decimal: dot)
    """
    if pd.isna(value) or value == '':
        return 0.0
    
    if isinstance(value, (int, float)):
        return float(value)
    
    # Convert to string and clean
    value_str = str(value).strip()
    
    # Check if it's Italian format (comma as decimal separator)
    if ',' in value_str:
        # Remove dots (thousands separator) and replace comma with dot
        value_str = value_str.replace('.', '').replace(',', '.')
    
    try:
        return float(value_str)
    except ValueError:
        return 0.0

def categorize_transaction(row):
    """
    Categorize transactions based on description.
    You should customize this function based on your spending patterns.
    """
    desc = str(row.get('Descrizione', '')).upper()
    desc_ext = str(row.get('Descrizione estesa', '')).upper()
    amount = row.get('Amount', 0)
    
    # Combine both descriptions for better matching
    full_desc = f"{desc} {desc_ext}"
    
    # Income
    if amount > 0:
        if 'BONIFICO' in desc or 'ACCREDITO' in desc:
            return 'Income'
        return 'Other Income'
    
    # Expenses - Tax related
    if 'F24' in full_desc or 'AGENZIA ENTRATE' in full_desc or 'TRIBUTI' in full_desc:
        return 'Taxes'
    
    # Groceries & Supermarkets
    if any(keyword in full_desc for keyword in ['CONAD', 'ESSELUNGA', 'COOP', 'CARREFOUR', 
                                                  'LIDL', 'EUROSPIN', 'ALDI', 'BENNET',
                                                  'PAM', 'TIGROS', 'DESPAR']):
        return 'Groceries'
    
    # Restaurants & Food
    if any(keyword in full_desc for keyword in ['RISTORANTE', 'BAR', 'PIZZERIA', 'TRATTORIA',
                                                  'MCDONALD', 'BURGER', 'KFC']):
        return 'Restaurants'
    
    # Shopping & Clothing
    if any(keyword in full_desc for keyword in ['TEZENIS', 'ZARA', 'H&M', 'INTIMISSIMI',
                                                  'CALZEDONIA', 'BENETTON', 'DECATHLON',
                                                  'NIKE', 'ADIDAS']):
        return 'Shopping'
    
    # Transport
    if any(keyword in full_desc for keyword in ['CARBURANTE', 'BENZINA', 'ENI', 'IP', 'Q8',
                                                  'TRENITALIA', 'ITALO', 'ATM', 'UBER',
                                                  'TAXI', 'PARKING', 'PARCHEGGIO']):
        return 'Transport'
    
    # Utilities
    if any(keyword in full_desc for keyword in ['ENEL', 'ENI GAS', 'A2A', 'VODAFONE',
                                                  'TIM', 'WIND', 'FASTWEB', 'TELECOM']):
        return 'Utilities'
    
    # Healthcare
    if any(keyword in full_desc for keyword in ['FARMACIA', 'PHARMACY', 'DOCTOR', 'MEDICO',
                                                  'HOSPITAL', 'OSPEDALE']):
        return 'Healthcare'
    
    # Entertainment
    if any(keyword in full_desc for keyword in ['CINEMA', 'NETFLIX', 'SPOTIFY', 'AMAZON PRIME',
                                                  'TEATRO', 'CONCERTO']):
        return 'Entertainment'
    
    # Generic POS payment
    if 'POS' in desc or 'PAGAMENTO' in desc:
        return 'Other Expenses'
    
    # ATM withdrawal
    if 'PRELIEVO' in desc or 'ATM' in desc or 'BANCOMAT' in desc:
        return 'Cash Withdrawal'
    
    # Bank fees
    if 'COMMISSIONI' in full_desc or 'SPESE' in full_desc or 'CANONE' in full_desc:
        return 'Bank Fees'
    
    return 'Uncategorized'

def load_and_process_data(uploaded_file, skip_rows=27):
    """
    Load and process the bank statement CSV/Excel file.
    
    Parameters:
    - uploaded_file: File object from Streamlit uploader
    - skip_rows: Number of rows to skip (default 27 for your bank format)
    
    Returns:
    - Cleaned pandas DataFrame
    """
    try:
        # Determine file type and read accordingly
        if uploaded_file.name.endswith('.csv'):
            # Try different encodings common for Italian banks
            for encoding in ['latin1', 'utf-8', 'iso-8859-1', 'cp1252']:
                try:
                    df = pd.read_csv(uploaded_file, encoding=encoding, skiprows=skip_rows)
                    break
                except UnicodeDecodeError:
                    continue
        else:  # Excel file
            df = pd.read_excel(uploaded_file, skiprows=skip_rows)
        
        # Find the actual header row if needed (look for 'Data contabile')
        if 'Data contabile' not in df.columns:
            # Try to find the header row dynamically
            uploaded_file.seek(0)
            temp_df = pd.read_csv(uploaded_file, encoding='latin1', nrows=50) if uploaded_file.name.endswith('.csv') else pd.read_excel(uploaded_file, nrows=50)
            
            for i in range(len(temp_df)):
                if 'Data contabile' in str(temp_df.iloc[i].values):
                    uploaded_file.seek(0)
                    df = pd.read_csv(uploaded_file, encoding='latin1', skiprows=i) if uploaded_file.name.endswith('.csv') else pd.read_excel(uploaded_file, skiprows=i)
                    break
        
        # Clean column names
        df.columns = df.columns.str.strip()
        
        # Filter rows where 'Data contabile' is a valid date
        df['Data contabile'] = pd.to_datetime(df['Data contabile'], errors='coerce', dayfirst=True)
        df = df[df['Data contabile'].notna()].copy()
        
        # Process Accrediti (Credits/Income) and Addebiti (Debits/Expenses)
        if 'Accrediti' in df.columns:
            df['Accrediti'] = df['Accrediti'].apply(clean_italian_number)
        else:
            df['Accrediti'] = 0.0
        
        if 'Addebiti' in df.columns:
            # Addebiti are already negative in most bank formats, but ensure they are
            df['Addebiti_raw'] = df['Addebiti'].apply(clean_italian_number)
            # Make sure expenses are negative
            df['Addebiti'] = df['Addebiti_raw'].apply(lambda x: -abs(x) if x != 0 else 0.0)
        else:
            df['Addebiti'] = 0.0
        
        # Create unified Amount column
        df['Amount'] = df['Accrediti'] + df['Addebiti']
        
        # Auto-categorize transactions
        df['Category'] = df.apply(categorize_transaction, axis=1)
        
        # Sort by date
        df = df.sort_values('Data contabile').reset_index(drop=True)
        
        return df
    
    except Exception as e:
        raise Exception(f"Error processing file: {str(e)}")

def calculate_metrics(df, start_date=None, end_date=None):
    """
    Calculate key financial metrics from the dataframe.
    
    Returns:
    - Dictionary with metrics
    """
    # Filter by date range if provided
    if start_date and end_date:
        mask = (df['Data contabile'] >= start_date) & (df['Data contabile'] <= end_date)
        df = df[mask]
    
    total_income = df[df['Amount'] > 0]['Amount'].sum()
    total_expenses = abs(df[df['Amount'] < 0]['Amount'].sum())
    net_balance = total_income - total_expenses
    savings_rate = (net_balance / total_income * 100) if total_income > 0 else 0
    
    # Category breakdown
    category_breakdown = df[df['Amount'] < 0].groupby('Category')['Amount'].sum().abs()
    
    # Daily burn rate
    if not df.empty:
        date_range = (df['Data contabile'].max() - df['Data contabile'].min()).days
        daily_burn = total_expenses / date_range if date_range > 0 else 0
    else:
        daily_burn = 0
    
    return {
        'total_income': total_income,
        'total_expenses': total_expenses,
        'net_balance': net_balance,
        'savings_rate': savings_rate,
        'daily_burn': daily_burn,
        'category_breakdown': category_breakdown,
        'transaction_count': len(df)
    }

def get_date_range_options(df):
    """
    Generate date range options based on the data.
    """
    if df.empty:
        return []
    
    min_date = df['Data contabile'].min()
    max_date = df['Data contabile'].max()
    
    options = {
        'All Time': (min_date, max_date),
        'Last 30 Days': (max_date - timedelta(days=30), max_date),
        'Last 60 Days': (max_date - timedelta(days=60), max_date),
        'Last 90 Days': (max_date - timedelta(days=90), max_date),
        'This Month': (max_date.replace(day=1), max_date),
    }
    
    return options
