import streamlit as st
import pandas as pd
import os
import plotly.express as px

st.set_page_config(page_title="Income & Expense Tracker", page_icon="💰")
st.title("💰 Income & Expense Tracker")

DATA_FILE = "records.csv"


def load_data():
    if os.path.exists(DATA_FILE):
        return pd.read_csv(DATA_FILE)
    else:
        return pd.DataFrame(columns=["Date", "Type", "Category", "Amount", "Description"])


def save_data(df):
    df.to_csv(DATA_FILE, index=False)


df = load_data()

# --- Add new record ---
st.header("➕ Add New Record")

with st.form("record_form"):
    date = st.date_input("Date")
    type_ = st.selectbox("Type", ["Income", "Expense"])
    category = st.text_input("Category", placeholder="e.g. Salary, Food, Rent")
    amount_text = st.text_input(
        "Amount(s)",
        placeholder="e.g. 10, 25, 7.5  (you can enter several, they will be summed)"
    )
    description = st.text_input("Description", placeholder="optional")
    submitted = st.form_submit_button("Add")

if submitted:
    new_row = pd.DataFrame(
        [[date, type_, category, amount, description]],
        columns=["Date", "Type", "Category", "Amount", "Description"]
    )
    df = pd.concat([df, new_row], ignore_index=True)
    save_data(df)
    st.success("Record added!")

# --- Date range filter ---
st.header("🔎 Filter by Date")

# Convert dates safely; bad values become NaT (empty) instead of crashing
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
df = df.dropna(subset=["Date"]).reset_index(drop=True)

# Make sure Amount is numeric too
df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce").fillna(0.0)

if len(df) > 0:
    col_from, col_to = st.columns(2)
    date_from = col_from.date_input("From", value=df["Date"].min())
    date_to = col_to.date_input("To", value=df["Date"].max())

    mask = (df["Date"] >= pd.to_datetime(date_from)) & (df["Date"] <= pd.to_datetime(date_to))
    filtered = df[mask]
else:
    filtered = df
    st.info("No records yet. Add one above to see the filter.")

# --- Balance summary ---
st.header("📊 Summary")

total_income = filtered[filtered["Type"] == "Income"]["Amount"].sum()
total_expense = filtered[filtered["Type"] == "Expense"]["Amount"].sum()
balance = total_income - total_expense

col1, col2, col3 = st.columns(3)
col1.metric("Total Income", f"{total_income:.2f}")
col2.metric("Total Expense", f"{total_expense:.2f}")
col3.metric("Balance", f"{balance:.2f}")

# --- Records table (editable, with delete) ---
st.header("📋 Records")
st.caption("To delete a row: select it with the checkbox on the left, press the Delete key, then click Save changes.")

if len(df) > 0:
    edited = st.data_editor(
        filtered,
        use_container_width=True,
        num_rows="dynamic",
        key="editor"
    )

    if st.button("💾 Save changes"):
        save_data(edited)
        st.success("Changes saved!")
        st.rerun()
else:
    st.info("No records yet.")

# --- Charts ---
st.header("📈 Charts")

if len(filtered) > 0:
    # Pie chart: income vs expense
    summary_df = pd.DataFrame({
        "Type": ["Income", "Expense"],
        "Amount": [total_income, total_expense]
    })
    pie = px.pie(summary_df, names="Type", values="Amount", title="Income vs Expense")
    st.plotly_chart(pie, use_container_width=True)

    # Bar chart: expenses by category
    expenses = filtered[filtered["Type"] == "Expense"]
    if len(expenses) > 0:
        by_category = expenses.groupby("Category")["Amount"].sum().reset_index()
        bar = px.bar(by_category, x="Category", y="Amount", title="Expenses by Category")
        st.plotly_chart(bar, use_container_width=True)
    else:
        st.info("No expenses to show in the category chart yet.")
else:
    st.info("Add some records to see charts.")