import streamlit as st

from auth import register, login
from dashboard import get_balances, calculate_interest
from transactions import deposit, withdraw, transfer, get_users
from history import get_history
from admin import admin_stats, view_all

st.set_page_config("Bank System", layout="wide")
st.title("🏦 Smart Bank Management System")

if "user" not in st.session_state:
    st.session_state.user = None
    st.session_state.role = None

menu = ["Login", "Register"]
choice = st.sidebar.selectbox("Menu", menu)

# ---------------- REGISTER ----------------
if choice == "Register":
    st.subheader("📝 Register")
    u = st.text_input("Username")
    p = st.text_input("Password", type="password")
    e = st.text_input("Email")
    ph = st.text_input("Phone")
    if st.button("Register"):
        st.success(register(u, p, e, ph))

# ---------------- LOGIN ----------------
if choice == "Login":
    st.subheader("🔐 Login")
    u = st.text_input("Username")
    p = st.text_input("Password", type="password")
    if st.button("Login"):
        res = login(u, p)
        if res:
            st.session_state.user = u
            st.session_state.role = res[0]
            st.success("Login successful")
        else:
            st.error("Invalid credentials")

# ================= USER DASHBOARD =================
if st.session_state.user and st.session_state.role == "user":

    st.sidebar.success(f"👤 {st.session_state.user}")
    page = st.sidebar.radio(
        "Menu",
        ["Dashboard", "Deposit", "Withdraw", "Transfer", "Transactions"]
    )

    # ---------- DASHBOARD ----------
    if page == "Dashboard":
        st.subheader("📊 Account Overview")

        colA, colB = st.columns(2)
        with colA:
            fd_years = st.slider("FD Duration (Years)", 1, 10, 2)
        with colB:
            rd_years = st.slider("RD Duration (Years)", 1, 10, 1)

        data = get_balances(st.session_state.user)

        for acc, bal,years in data:
            with st.container():
                c1, c2, c3 = st.columns(3)
                c1.markdown(f"### {acc.upper()}")
                c2.write(f"💰 Balance: ₹{bal}")
                c3.write(
                    f"📈 Maturity: ₹{calculate_interest(acc, bal, years):.2f}"
                )
                st.divider()

    # ---------- DEPOSIT ----------
    if page == "Deposit":
      st.subheader("➕ Deposit Money")

    acc = st.selectbox(
        "Account Type",
        ["saving", "fixed", "recurring"]
    )

    amount = st.number_input(
        "Amount",
        min_value=0,
        step=100
    )

    years = 0
    if acc in ["fixed", "recurring"]:
        years = st.number_input(
            "Duration (Years)",
            min_value=1,
            max_value=10,
            step=1
        )

    if st.button("Deposit"):
        st.success(
            deposit(
                st.session_state.user,
                acc,
                amount,
                years
            )
        )


    # ---------- WITHDRAW ----------
    if page == "Withdraw":
        st.subheader("➖ Withdraw Money")
        acc = st.selectbox(
    "Account Type", 
    ["saving", "fixed", "recurring"],
    key="account_type_select"  # Add unique key here
)
        amt = st.number_input("Amount", step=100)
        if st.button("Withdraw"):
            st.success(withdraw(st.session_state.user, acc, amt))

    # ---------- TRANSFER ----------
    if page == "Transfer":
        st.subheader("🔁 Transfer Money")
        users = get_users(st.session_state.user)
        to_user = st.selectbox("Select Receiver", users)
        acc = st.selectbox(
    "Account Type", 
    ["saving", "fixed", "recurring"],
    key="account_type_selectbox"  # Add this
)
        amt = st.number_input("Amount", step=100)
        if st.button("Transfer"):
            st.success(transfer(st.session_state.user, to_user, acc, amt))

    # ---------- TRANSACTIONS ----------
    if page == "Transactions":
        st.subheader("📜 Transaction History")
        st.table(get_history(st.session_state.user))

# ================= ADMIN PANEL =================
if st.session_state.user and st.session_state.role == "admin":
    st.subheader("🛠 Admin Panel")

    total_users, total_balance = admin_stats()

    c1, c2 = st.columns(2)
    c1.metric("👥 Total Users", total_users)
    c2.metric("💰 Bank Balance", f"₹{total_balance}")

    st.subheader("📋 All Accounts")
    st.table(view_all())
