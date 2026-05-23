import streamlit as st
from datetime import date
import requests
import pandas as pd
from typing import List

API_URL = "http://127.0.0.1:8000"

# Page config
st.set_page_config(page_title="Expense Tracker", layout="wide")
st.title("💰 Expense Tracking System")

# Sidebar for date selection
expense_date = st.sidebar.date_input(
    "📅 Select Date:",
    value=date(2024, 8, 15)
)

tab1, tab2 = st.tabs(["📝 Add/Update Expenses", "📊 Analytics"])

# ======================== TAB 1: ADD/UPDATE EXPENSES ========================
with tab1:
    col1, col2 = st.columns([2, 1])

    with col1:
        st.subheader(f"Expenses for {expense_date}")

    # Fetch existing expenses
    try:
        response = requests.get(f"{API_URL}/get_data/{expense_date}")

        if response.status_code == 200:
            existing_expenses = response.json()

            # Handle different response formats
            if isinstance(existing_expenses, dict) and "expenses" in existing_expenses:
                existing_expenses = existing_expenses["expenses"]

            if existing_expenses and len(existing_expenses) > 0:
                st.subheader("📋 Existing Expenses")
                df = pd.DataFrame(existing_expenses)
                st.dataframe(df, use_container_width=True, hide_index=True)
            else:
                st.info("No expenses found for this date")
        else:
            st.warning(f"Could not fetch expenses: {response.status_code}")

    except Exception as e:
        st.error(f"❌ Connection error: {e}")

    st.divider()

    # Add/Update expenses
    st.subheader("➕ Add New Expenses")

    # Initialize session state
    if "expense_list" not in st.session_state:
        st.session_state.expense_list = [
            {"amount": 0.0, "category": "Food", "notes": ""}
        ]

    categories = ["Food", "Rent", "Transport", "Shopping", "Entertainment", "Other"]

    # Display expense inputs (NO FORMS, just columns)
    for i in range(len(st.session_state.expense_list)):
        col1, col2, col3, col4 = st.columns([1.5, 1.5, 2, 0.5])

        with col1:
            st.session_state.expense_list[i]["amount"] = st.number_input(
                f"Amount {i + 1}",
                value=st.session_state.expense_list[i]["amount"],
                min_value=0.0,
                step=0.01,
                key=f"amount_{i}"
            )

        with col2:
            st.session_state.expense_list[i]["category"] = st.selectbox(
                f"Category {i + 1}",
                options=categories,
                index=categories.index(st.session_state.expense_list[i]["category"]),
                key=f"category_{i}"
            )

        with col3:
            st.session_state.expense_list[i]["notes"] = st.text_input(
                f"Notes {i + 1}",
                value=st.session_state.expense_list[i]["notes"],
                key=f"notes_{i}",
                placeholder="Add notes..."
            )

        with col4:
            if st.button("❌ Remove", key=f"delete_{i}"):
                st.session_state.expense_list.pop(i)
                st.rerun()

    st.divider()

    # Buttons for add and submit
    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("➕ Add Another Expense"):
            st.session_state.expense_list.append({
                "amount": 0.0,
                "category": "Food",
                "notes": ""
            })
            st.rerun()

    with col2:
        if st.button("📥 Insert Only (Keep Existing)", use_container_width=True):
            # Filter out empty expenses
            filtered_expenses = [
                exp for exp in st.session_state.expense_list
                if exp["amount"] > 0
            ]

            if not filtered_expenses:
                st.warning("⚠️ Please add at least one expense with amount > 0")
            else:
                try:
                    response = requests.post(
                        f"{API_URL}/get_expenses/{expense_date}",
                        json=filtered_expenses
                    )

                    if response.status_code == 200:
                        st.success(f"✅ Successfully inserted {len(filtered_expenses)} expense(s)!")
                        st.session_state.expense_list = [
                            {"amount": 0.0, "category": "Food", "notes": ""}
                        ]
                        st.rerun()
                    else:
                        st.error(f"❌ Insert failed: {response.text}")

                except Exception as e:
                    st.error(f"❌ Error: {e}")

    with col3:
        if st.button("🔄 Update All (Replace All)", type="primary", use_container_width=True):
            # Filter out empty expenses
            filtered_expenses = [
                exp for exp in st.session_state.expense_list
                if exp["amount"] > 0
            ]

            if not filtered_expenses:
                st.warning("⚠️ Please add at least one expense with amount > 0")
            else:
                try:
                    response = requests.post(
                        f"{API_URL}/get_data/{expense_date}",
                        json=filtered_expenses
                    )

                    if response.status_code == 200:
                        st.success(f"✅ Successfully replaced all expenses! ({len(filtered_expenses)} new expense(s))")
                        st.session_state.expense_list = [
                            {"amount": 0.0, "category": "Food", "notes": ""}
                        ]
                        st.rerun()
                    else:
                        st.error(f"❌ Update failed: {response.text}")

                except Exception as e:
                    st.error(f"❌ Error: {e}")

with tab2:
    st.subheader("📊 Expense Analytics")

    # Date range input
    col1, col2 = st.columns(2)

    with col1:
        start_date_analytics = st.date_input(
            "📅 Start Date:",
            value=date(2024, 8, 1),
            key="start_date_analytics"
        )

    with col2:
        end_date_analytics = st.date_input(
            "📅 End Date:",
            value=date(2024, 8, 31),
            key="end_date_analytics"
        )

    # Validate date range
    if start_date_analytics > end_date_analytics:
        st.error("❌ Start date cannot be after end date!")
    else:
        # Fetch analytics data
        if st.button("🔍 Get Analytics", type="primary", use_container_width=True):
            try:
                response = requests.post(
                    f"{API_URL}/analytics",
                    json={
                        "start_date": str(start_date_analytics),
                        "end_date": str(end_date_analytics)
                    }
                )

                if response.status_code == 200:
                    analytics_data = response.json()

                    if analytics_data and len(analytics_data) > 0:
                        df = pd.DataFrame(analytics_data)

                        st.divider()

                        # Display metrics
                        col1, col2, col3 = st.columns(3)

                        with col1:
                            total = df["total"].sum()
                            st.metric("💰 Total Expenses", f"₹{total:.2f}")

                        with col2:
                            avg = df["total"].mean()
                            st.metric("📊 Average by Category", f"₹{avg:.2f}")

                        with col3:
                            categories_count = len(df)
                            st.metric("🏷️ Categories", categories_count)

                        st.divider()

                        # Breakdown by category
                        st.subheader("📈 Breakdown by Category")

                        col1, col2 = st.columns(2)

                        with col1:
                            # Bar chart
                            chart_data = df.set_index("category")["total"].sort_values(ascending=False)
                            st.bar_chart(chart_data)

                        with col2:
                            # Detailed table
                            display_df = df[["category", "total", "percentage"]].copy()
                            display_df.columns = ["Category", "Amount (₹)", "Percentage (%)"]
                            display_df["Amount (₹)"] = display_df["Amount (₹)"].apply(lambda x: f"₹{x:.2f}")
                            display_df["Percentage (%)"] = display_df["Percentage (%)"].apply(lambda x: f"{x:.2f}%")

                            st.dataframe(display_df, use_container_width=True, hide_index=True)

                        st.divider()

                        # Pie chart
                        st.subheader("🥧 Distribution")
                        pie_data = df.set_index("category")["total"]
                        import plotly.graph_objects as go
                        fig = go.Figure(data=[go.Pie(labels=pie_data.index, values=pie_data.values)])
                        fig.update_layout(height=500)
                        st.plotly_chart(fig, use_container_width=True)

                    else:
                        st.info("📭 No expenses found for the selected date range")

                else:
                    st.error(f"❌ Error fetching analytics: {response.status_code}")

            except Exception as e:
                st.error(f"❌ Error: {e}")