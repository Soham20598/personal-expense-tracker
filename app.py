
import streamlit as st
import pandas as pd
from datetime import date

from database import create_database, add_expense, get_expenses

# Initialize database
create_database()

# Page configuration
st.set_page_config(
    page_title="Personal Expense Tracker",
    page_icon="💰",
    layout="wide"
)

st.title("💰 Personal Expense Tracker")
st.write("Manage your daily expenses and understand your spending habits.")

# Sidebar
st.sidebar.header("Add New Expense")

with st.sidebar.form("expense_form"):

    description = st.text_input("Expense Description")

    amount = st.number_input(
        "Amount (₹)",
        min_value=0.0,
        step=10.0
    )

    category = st.selectbox(
        "Category",
        ["Food", "Travel", "Shopping", "Education",
         "Entertainment", "Bills", "Other"]
    )

    expense_date = st.date_input("Date", value=date.today())

    submit = st.form_submit_button("Add Expense")

    if submit:
        if description.strip() and amount > 0:
            add_expense(
                description,
                amount,
                category,
                expense_date.isoformat()
            )
            st.success("Expense added successfully!")
            st.rerun()
        else:
            st.error("Enter a description and valid amount.")

# Retrieve expenses
expenses = get_expenses()

if expenses:

    df = pd.DataFrame(
        expenses,
        columns=["ID", "Description", "Amount", "Category", "Date"]
    )

    # Summary metrics
    total_expense = df["Amount"].sum()
    transaction_count = len(df)
    average_expense = df["Amount"].mean()

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Spending", f"₹{total_expense:,.2f}")
    col2.metric("Transactions", transaction_count)
    col3.metric("Average Expense", f"₹{average_expense:,.2f}")

    st.divider()

    # Expense history
    st.subheader("Transaction History")

    st.dataframe(
        df.drop(columns=["ID"]),
        use_container_width=True,
        hide_index=True
    )

    # Category analysis
    st.subheader("Spending by Category")

    category_data = df.groupby("Category")["Amount"].sum()

    st.bar_chart(category_data)

    # Recent expense records
    st.subheader("Expense Distribution")

    st.write("Your spending breakdown across different categories:")

    st.dataframe(
        category_data.reset_index(),
        use_container_width=True,
        hide_index=True
    )

else:
    st.info("No expenses recorded yet. Add your first expense using the sidebar!")
