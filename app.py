import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------------------------
# Page Configuration
# -------------------------------------------------

st.set_page_config(
    page_title="Personal Expense Tracker",
    page_icon="💰",
    layout="wide"
)

# -------------------------------------------------
# Custom CSS
# -------------------------------------------------

st.markdown("""
<style>

.main{
    background-color:#f8f9fa;
}

h1,h2,h3{
    color:#1f4e79;
}

div[data-testid="metric-container"]{
    background:#ffffff;
    border-radius:10px;
    padding:15px;
    border:1px solid #e6e6e6;
    box-shadow:0px 2px 8px rgba(0,0,0,0.05);
}

.stButton>button{
    width:100%;
    background:#1f77b4;
    color:white;
    font-size:18px;
    border-radius:10px;
}

</style>
""", unsafe_allow_html=True)

# -------------------------------------------------
# Header
# -------------------------------------------------

st.title("💰 Personal Expense Tracker")
st.write("Analyze your monthly expenses using **NumPy** and visualize your spending.")

st.divider()

# -------------------------------------------------
# Sidebar
# -------------------------------------------------

st.sidebar.title("Expense Details")

income = st.sidebar.number_input(
    "Monthly Income (₹)",
    min_value=1.0,
    value=50000.0,
    step=100.0
)

number = st.sidebar.slider(
    "Number of Expenses",
    1,
    15,
    5
)

expense_names = []
expense_amounts = []

st.header("Enter Your Expenses")

for i in range(number):

    c1,c2 = st.columns([2,1])

    with c1:
        name = st.text_input(
            f"Expense Name {i+1}",
            key=f"name{i}"
        )

    with c2:
        amount = st.number_input(
            f"Amount {i+1}",
            min_value=0.0,
            key=f"amount{i}"
        )

    expense_names.append(name)
    expense_amounts.append(amount)

generate = st.button("Generate Report", key="generate_report")

# ==========================================================
# PART 2 - ANALYSIS
# ==========================================================

if generate:

    # ---------------------------------------------
    # Validation
    # ---------------------------------------------

    if any(name.strip() == "" for name in expense_names):
        st.error("Please enter all expense names.")
        st.stop()

    if len(set(name.lower() for name in expense_names)) != len(expense_names):
        st.error("Duplicate expense names are not allowed.")
        st.stop()

    expense_amounts = np.array(expense_amounts)

    total_expense = np.sum(expense_amounts)

    average_expense = np.mean(expense_amounts)

    highest_expense = np.max(expense_amounts)

    lowest_expense = np.min(expense_amounts)

    median_expense = np.median(expense_amounts)

    std_expense = np.std(expense_amounts)

    remaining_balance = income - total_expense

    savings_percentage = (remaining_balance / income) * 100

    highest_category = expense_names[np.argmax(expense_amounts)]

    lowest_category = expense_names[np.argmin(expense_amounts)]

    if total_expense == 0:
        expense_percentages = np.zeros(len(expense_amounts))
    else:
        expense_percentages = (expense_amounts / total_expense) * 100

    # ---------------------------------------------
    # Budget Status
    # ---------------------------------------------

    if total_expense > income:
        budget_status = "🔴 Critical"

    elif remaining_balance <= income * 0.10:
        budget_status = "🟠 Warning"

    else:
        budget_status = "🟢 Safe"

    # ---------------------------------------------
    # Financial Health Score
    # ---------------------------------------------

    health_score = 100

    if total_expense > income:
        health_score -= 40

    if savings_percentage < 20:
        health_score -= 20

    if np.max(expense_percentages) > 50:
        health_score -= 15

    if remaining_balance < income * 0.10:
        health_score -= 15

    if std_expense > average_expense:
        health_score -= 10

    health_score = max(0, health_score)

    if health_score >= 90:
        grade = "Excellent"

    elif health_score >= 75:
        grade = "Good"

    elif health_score >= 60:
        grade = "Average"

    elif health_score >= 40:
        grade = "Poor"

    else:
        grade = "Critical"

    st.success("Expense Report Generated Successfully!")

    st.divider()

    # ---------------------------------------------
    # Dashboard Metrics
    # ---------------------------------------------

    st.header("📊 Dashboard")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Monthly Income",
        f"₹{income:,.2f}"
    )

    col2.metric(
        "Total Expense",
        f"₹{total_expense:,.2f}"
    )

    col3.metric(
        "Remaining Balance",
        f"₹{remaining_balance:,.2f}"
    )

    col4.metric(
        "Savings",
        f"{savings_percentage:.2f}%"
    )

    st.divider()

    col5, col6, col7 = st.columns(3)

    col5.metric(
        "Highest Expense",
        highest_category
    )

    col6.metric(
        "Lowest Expense",
        lowest_category
    )

    col7.metric(
        "Health Score",
        f"{health_score}/100"
    )

    st.info(f"**Budget Status:** {budget_status}")

    st.success(f"**Financial Grade:** {grade}")

    st.divider()

    # ---------------------------------------------
    # Expense DataFrame
    # ---------------------------------------------

    df = pd.DataFrame({

        "Expense Category": expense_names,

        "Amount (₹)": expense_amounts,

        "Expense %": np.round(expense_percentages,2)

    })

    st.subheader("📋 Expense Details")

    st.dataframe(
        df,
        use_container_width=True
    )

    # ==========================================================
    # PART 3 - CHARTS & INSIGHTS
    # ==========================================================

    st.divider()

    st.header("📊 Expense Visualization")

    chart_col1, chart_col2 = st.columns(2)

    # ---------------------------------------------
    # Bar Chart
    # ---------------------------------------------

    with chart_col1:

        st.subheader("Expense by Category")

        st.bar_chart(
            df.set_index("Expense Category")["Amount (₹)"]
        )

    # ---------------------------------------------
    # Pie Chart
    # ---------------------------------------------

    with chart_col2:

        st.subheader("Expense Distribution")

        pie_df = df.set_index("Expense Category")

        st.pyplot(
            pie_df["Amount (₹)"].plot.pie(
                autopct="%1.1f%%",
                ylabel="",
                figsize=(6,6)
            ).get_figure()
        )

    st.divider()

    # ---------------------------------------------
    # Statistics
    # ---------------------------------------------

    st.header("📈 Statistics")

    stat1, stat2, stat3 = st.columns(3)

    stat1.metric(
        "Average Expense",
        f"₹{average_expense:,.2f}"
    )

    stat2.metric(
        "Median Expense",
        f"₹{median_expense:,.2f}"
    )

    stat3.metric(
        "Standard Deviation",
        f"₹{std_expense:,.2f}"
    )

    st.divider()

    # ---------------------------------------------
    # Personalized Suggestions
    # ---------------------------------------------

    st.header("💡 Financial Suggestions")

    suggestions = []

    if total_expense > income:
        suggestions.append(
            "❌ Your expenses exceed your monthly income."
        )

    if savings_percentage < 20:
        suggestions.append(
            "⚠ Try saving at least 20% of your income."
        )

    if np.max(expense_percentages) > 50:
        suggestions.append(
            f"📌 {highest_category} takes more than 50% of your expenses."
        )

    if remaining_balance < income * 0.10:
        suggestions.append(
            "💰 Build an emergency fund."
        )

    if std_expense > average_expense:
        suggestions.append(
            "📊 Your spending pattern is highly uneven."
        )

    if len(suggestions) == 0:

        st.success(
            "🎉 Excellent! Your monthly budget looks healthy."
        )

    else:

        for item in suggestions:
            st.warning(item)

    st.divider()

    # ---------------------------------------------
    # Download Report
    # ---------------------------------------------

    st.header("📥 Download Report")

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(

        label="⬇ Download Expense Report",

        data=csv,

        file_name="Expense_Report.csv",

        mime="text/csv"

    )

    st.divider()

    # ---------------------------------------------
    # Footer
    # ---------------------------------------------

    st.markdown(
        """
        ---
        ### 💰 Personal Expense Tracker
        Developed using **Python, NumPy, Pandas and Streamlit**

        © 2026 All Rights Reserved.
        """
    )

generate = st.button("Generate Report")
