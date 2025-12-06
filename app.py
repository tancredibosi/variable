import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
from data_processor import load_and_process_data, calculate_metrics, get_date_range_options

# Page configuration
st.set_page_config(
    page_title="Money Tracker",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load custom CSS
def load_css():
    css_file = Path(__file__).parent / "style.css"
    with open(css_file) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

# App title
st.title("💰 Personal Finance Tracker")
st.markdown("Upload your bank statement to analyze your income, expenses, and savings.")

# Sidebar
with st.sidebar:
    st.header("📊 Settings")
    
    # File uploader
    uploaded_file = st.file_uploader(
        "Upload Bank Statement",
        type=['csv', 'xlsx', 'xls'],
        help="Upload your monthly bank statement in CSV or Excel format"
    )
    
    st.markdown("---")
    
    # Skip rows configuration
    skip_rows = st.number_input(
        "Header rows to skip",
        min_value=0,
        max_value=100,
        value=27,
        help="Number of rows to skip before the actual data starts (default: 27)"
    )
    
    st.markdown("---")
    
    # Asset allocation input
    st.subheader("💼 Manual Asset Input")
    st.markdown("*Add your assets to calculate net worth*")
    
    cash = st.number_input("💵 Cash", min_value=0.0, value=0.0, step=100.0, format="%.2f")
    investments = st.number_input("📈 Investments", min_value=0.0, value=0.0, step=100.0, format="%.2f")
    savings = st.number_input("🏦 Savings Account", min_value=0.0, value=0.0, step=100.0, format="%.2f")
    other_assets = st.number_input("🔑 Other Assets", min_value=0.0, value=0.0, step=100.0, format="%.2f")
    
    total_assets = cash + investments + savings + other_assets
    
    st.markdown("---")
    st.markdown("### 📘 How to use:")
    st.markdown("""
    1. Upload your bank statement
    2. Adjust header skip rows if needed
    3. Select a date range
    4. View your financial insights
    """)

# Main content
if uploaded_file is not None:
    try:
        with st.spinner("Processing your data..."):
            df = load_and_process_data(uploaded_file, skip_rows=skip_rows)
        
        st.success(f"✅ Successfully loaded {len(df)} transactions!")
        
        # Debug info (expandable)
        with st.expander("🔍 Data Processing Info (Debug)"):
            col_debug1, col_debug2, col_debug3 = st.columns(3)
            with col_debug1:
                income_count = len(df[df['Amount'] > 0])
                st.metric("Income Transactions", income_count)
            with col_debug2:
                expense_count = len(df[df['Amount'] < 0])
                st.metric("Expense Transactions", expense_count)
            with col_debug3:
                categories = df['Category'].nunique()
                st.metric("Unique Categories", categories)
            
            st.write("**Category Distribution:**")
            category_counts = df['Category'].value_counts()
            st.dataframe(category_counts, use_container_width=True)
        
        # Date range selector
        st.markdown("---")
        col1, col2 = st.columns([2, 1])
        
        with col1:
            date_ranges = get_date_range_options(df)
            selected_range = st.selectbox(
                "📅 Select Date Range",
                options=list(date_ranges.keys()),
                index=0
            )
        
        with col2:
            # Option for custom date range
            use_custom = st.checkbox("Use custom dates")
        
        if use_custom:
            col_start, col_end = st.columns(2)
            with col_start:
                start_date = st.date_input(
                    "Start Date",
                    value=df['Data contabile'].min()
                )
            with col_end:
                end_date = st.date_input(
                    "End Date",
                    value=df['Data contabile'].max()
                )
            start_date = pd.Timestamp(start_date)
            end_date = pd.Timestamp(end_date)
        else:
            start_date, end_date = date_ranges[selected_range]
        
        # Calculate metrics for selected period
        metrics = calculate_metrics(df, start_date, end_date)
        
        # Filter dataframe for selected period
        df_filtered = df[(df['Data contabile'] >= start_date) & (df['Data contabile'] <= end_date)]
        
        # KPI Cards
        st.markdown("---")
        st.subheader("📈 Key Metrics")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric(
                label="💵 Total Income",
                value=f"€{metrics['total_income']:,.2f}",
                delta=f"{metrics['transaction_count']} transactions"
            )
        
        with col2:
            st.metric(
                label="💸 Total Expenses",
                value=f"€{metrics['total_expenses']:,.2f}",
                delta=f"€{metrics['daily_burn']:.2f}/day",
                delta_color="inverse"
            )
        
        with col3:
            st.metric(
                label="💰 Net Balance",
                value=f"€{metrics['net_balance']:,.2f}",
                delta=f"{metrics['savings_rate']:.1f}% savings rate"
            )
        
        with col4:
            net_worth = total_assets + metrics['net_balance']
            st.metric(
                label="🏆 Net Worth",
                value=f"€{net_worth:,.2f}",
                delta=f"Assets: €{total_assets:,.2f}"
            )
        
        # Visualizations
        st.markdown("---")
        
        # Row 1: Balance over time and Category breakdown
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📊 Cumulative Balance Over Time")
            
            # Calculate cumulative balance
            df_filtered_sorted = df_filtered.sort_values('Data contabile')
            df_filtered_sorted['Cumulative'] = df_filtered_sorted['Amount'].cumsum()
            
            fig_balance = px.line(
                df_filtered_sorted,
                x='Data contabile',
                y='Cumulative',
                title='Balance Trend',
                labels={'Data contabile': 'Date', 'Cumulative': 'Balance (€)'}
            )
            fig_balance.update_traces(line_color='#1f77b4', line_width=3)
            fig_balance.update_layout(hovermode='x unified')
            st.plotly_chart(fig_balance, use_container_width=True)
        
        with col2:
            st.subheader("🍩 Expenses by Category")
            
            if not metrics['category_breakdown'].empty:
                # Show category breakdown with values
                fig_pie = px.pie(
                    values=metrics['category_breakdown'].values,
                    names=metrics['category_breakdown'].index,
                    title='Spending Distribution',
                    hole=0.4
                )
                fig_pie.update_traces(
                    textposition='inside', 
                    textinfo='percent+label',
                    hovertemplate='<b>%{label}</b><br>€%{value:.2f}<br>%{percent}<extra></extra>'
                )
                st.plotly_chart(fig_pie, use_container_width=True)
                
                # Show top categories summary
                with st.expander("📋 Category Details"):
                    category_df = pd.DataFrame({
                        'Category': metrics['category_breakdown'].index,
                        'Amount (€)': metrics['category_breakdown'].values
                    }).sort_values('Amount (€)', ascending=False)
                    st.dataframe(category_df, use_container_width=True, hide_index=True)
            else:
                st.info("No expense data available for the selected period.")
        
        # Row 2: Daily burn rate and Income vs Expenses
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("🔥 Daily Spending Pattern")
            
            # Group by date and sum expenses
            daily_expenses = df_filtered[df_filtered['Amount'] < 0].groupby(
                df_filtered['Data contabile'].dt.date
            )['Amount'].sum().abs()
            
            if not daily_expenses.empty:
                fig_daily = px.bar(
                    x=daily_expenses.index,
                    y=daily_expenses.values,
                    title='Daily Expenses',
                    labels={'x': 'Date', 'y': 'Expenses (€)'}
                )
                fig_daily.update_traces(marker_color='#ff7f0e')
                st.plotly_chart(fig_daily, use_container_width=True)
            else:
                st.info("No expense data available for the selected period.")
        
        with col2:
            st.subheader("⚖️ Income vs Expenses")
            
            # Create a comparison chart
            comparison_data = pd.DataFrame({
                'Category': ['Income', 'Expenses', 'Net'],
                'Amount': [
                    metrics['total_income'],
                    -metrics['total_expenses'],
                    metrics['net_balance']
                ]
            })
            
            fig_comparison = px.bar(
                comparison_data,
                x='Category',
                y='Amount',
                title='Financial Summary',
                color='Category',
                color_discrete_map={
                    'Income': '#2ecc71',
                    'Expenses': '#e74c3c',
                    'Net': '#3498db'
                }
            )
            st.plotly_chart(fig_comparison, use_container_width=True)
        
        # Asset Allocation
        if total_assets > 0:
            st.markdown("---")
            st.subheader("💼 Asset Allocation")
            
            col1, col2 = st.columns([2, 1])
            
            with col1:
                asset_data = pd.DataFrame({
                    'Asset Type': ['Cash', 'Investments', 'Savings', 'Other'],
                    'Amount': [cash, investments, savings, other_assets]
                })
                asset_data = asset_data[asset_data['Amount'] > 0]
                
                if not asset_data.empty:
                    fig_assets = px.pie(
                        asset_data,
                        values='Amount',
                        names='Asset Type',
                        title='Asset Distribution',
                        hole=0.4,
                        color_discrete_sequence=px.colors.sequential.Viridis
                    )
                    st.plotly_chart(fig_assets, use_container_width=True)
            
            with col2:
                st.markdown("### 💎 Asset Summary")
                st.metric("Total Assets", f"€{total_assets:,.2f}")
                st.metric("Current Period Net", f"€{metrics['net_balance']:,.2f}")
                st.metric("Combined Net Worth", f"€{net_worth:,.2f}")
        
        # Detailed transactions table
        st.markdown("---")
        st.subheader("📋 Transaction Details")
        
        # Add filters
        col1, col2, col3 = st.columns(3)
        
        with col1:
            categories = ['All'] + sorted(df_filtered['Category'].unique().tolist())
            selected_category = st.selectbox("Filter by Category", categories)
        
        with col2:
            transaction_types = ['All', 'Income', 'Expenses']
            selected_type = st.selectbox("Filter by Type", transaction_types)
        
        with col3:
            min_amount = st.number_input("Min Amount (€)", value=0.0, step=10.0)
        
        # Apply filters
        df_display = df_filtered.copy()
        
        if selected_category != 'All':
            df_display = df_display[df_display['Category'] == selected_category]
        
        if selected_type == 'Income':
            df_display = df_display[df_display['Amount'] > 0]
        elif selected_type == 'Expenses':
            df_display = df_display[df_display['Amount'] < 0]
        
        df_display = df_display[abs(df_display['Amount']) >= min_amount]
        
        # Display table
        display_columns = ['Data contabile', 'Descrizione', 'Descrizione estesa', 'Category', 'Amount']
        available_columns = [col for col in display_columns if col in df_display.columns]
        
        st.dataframe(
            df_display[available_columns].sort_values('Data contabile', ascending=False),
            use_container_width=True,
            height=400
        )
        
        # Tax Overview for Autonomous Workers
        st.markdown("---")
        st.subheader("🧾 Tax & Freelance Overview")
        
        col1, col2, col3 = st.columns(3)
        
        # Calculate tax-related metrics
        tax_payments = df_filtered[df_filtered['Category'] == 'Taxes']['Amount'].sum()
        income_payments = df_filtered[df_filtered['Category'] == 'Income']['Amount'].sum()
        
        with col1:
            st.metric(
                label="💼 Gross Income",
                value=f"€{income_payments:,.2f}"
            )
        
        with col2:
            st.metric(
                label="🏛️ Tax Payments",
                value=f"€{abs(tax_payments):,.2f}",
                delta_color="inverse"
            )
        
        with col3:
            net_after_tax = income_payments + tax_payments  # tax_payments is already negative
            st.metric(
                label="💰 Net After Tax",
                value=f"€{net_after_tax:,.2f}"
            )
        
        # Download processed data
        st.markdown("---")
        col1, col2 = st.columns([1, 4])
        with col1:
            csv = df_filtered.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="📥 Download Data",
                data=csv,
                file_name=f"processed_transactions_{start_date.date()}_{end_date.date()}.csv",
                mime="text/csv"
            )
    
    except Exception as e:
        st.error(f"❌ Error processing file: {str(e)}")
        st.info("💡 Try adjusting the 'Header rows to skip' setting in the sidebar.")

else:
    # Welcome screen
    st.info("👆 Please upload your bank statement file to get started.")
    
    st.markdown("---")
    st.markdown("### 🎯 Features:")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        #### 📊 Analytics
        - Income & expense tracking
        - Savings rate calculation
        - Daily burn rate
        - Category breakdown
        """)
    
    with col2:
        st.markdown("""
        #### 💼 For Freelancers
        - Track variable income
        - Tax payment monitoring
        - Net vs gross income
        - Date range flexibility
        """)
    
    with col3:
        st.markdown("""
        #### 🎨 Visualizations
        - Interactive charts
        - Balance trends
        - Asset allocation
        - Spending patterns
        """)
    
    st.markdown("---")
    st.markdown("""
    ### 📝 Supported File Format:
    This app is designed for Italian bank statements with the following structure:
    - Header information in the first ~27 rows
    - Columns: Data contabile, Descrizione, Descrizione estesa, Accrediti, Addebiti
    - European number format (1.000,50)
    """)

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: gray;'>Built with Streamlit 🎈 | Your financial data stays on your device</div>",
    unsafe_allow_html=True
)
