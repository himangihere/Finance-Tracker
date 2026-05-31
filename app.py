import streamlit as st
import pandas as pd
import plotly.express as px
from database import init_db, add_transaction, get_all_transactions, delete_transaction
from datetime import date

# Init DB
init_db()

st.set_page_config(page_title="Finance Tracker", page_icon="$", layout="wide")
st.title(" Personal Finance Tracker")

# --- ADD TRANSACTION FORM ---
st.subheader("Add Transaction")

col1, col2, col3 = st.columns(3)
with col1:
    t_date = st.date_input("Date", value=date.today())
    t_type = st.selectbox("Type", ["Income", "Expense"])
with col2:
    t_category = st.selectbox("Category", ["Salary", "Food", "Rent", "Shopping", "Transport", "Entertainment", "Other"])
    t_amount = st.number_input("Amount (₹)", min_value=0.0, step=100.0)
with col3:
    t_note = st.text_input("Note (optional)")
    st.write("")
    st.write("")
    if st.button("➕ Add Transaction"):
        if t_amount > 0:
            add_transaction(str(t_date), t_type, t_category, t_amount, t_note)
            st.success("Transaction added!")
            st.rerun()
        else:
            st.error("Amount must be greater than 0")

st.divider()

# --- LOAD DATA ---
rows = get_all_transactions()
columns = ["ID", "Date", "Type", "Category", "Amount", "Note"]
df = pd.DataFrame(rows, columns=columns)

if df.empty:
    st.info("No transactions yet. Add one above!")
else:
    # --- SUMMARY CARDS ---
    st.subheader(" Summary")
    income = df[df["Type"] == "Income"]["Amount"].sum()
    expense = df[df["Type"] == "Expense"]["Amount"].sum()
    balance = income - expense

    c1, c2, c3 = st.columns(3)
    c1.metric("Total Income", f"₹{income:,.2f}")
    c2.metric("Total Expenses", f"₹{expense:,.2f}")
    c3.metric("Balance", f"₹{balance:,.2f}", delta=f"₹{balance:,.2f}")

    st.divider()

    # --- CHARTS ---
    st.subheader(" Spending by Category")
    col_a, col_b = st.columns(2)

    with col_a:
        expense_df = df[df["Type"] == "Expense"]
        if not expense_df.empty:
            pie = px.pie(expense_df, names="Category", values="Amount", title="Expense Breakdown")
            st.plotly_chart(pie, use_container_width=True)

    with col_b:
        bar = px.bar(df, x="Date", y="Amount", color="Type",
                     title="Income vs Expense Over Time",
                     color_discrete_map={"Income": "green", "Expense": "pink"})
        st.plotly_chart(bar, use_container_width=True)

    st.divider()

    # --- TRANSACTION HISTORY ---
    st.subheader(" Transaction History")
    st.dataframe(df.drop(columns=["ID"]), use_container_width=True)

    # Delete
    del_id = st.number_input("Enter Transaction ID to delete", min_value=1, step=1)
    if st.button(" Delete Transaction"):
        delete_transaction(del_id)
        st.warning("Transaction deleted.")
        st.rerun()