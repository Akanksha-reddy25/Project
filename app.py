import streamlit as st

# -------------------- PAGE CONFIG --------------------
st.set_page_config(page_title="Bank App", page_icon="🏦", layout="wide")

# -------------------- CUSTOM CSS --------------------
st.markdown("""
    <style>
    .main {
        background-color: #f5f7fa;
    }
    .card {
        padding: 20px;
        border-radius: 15px;
        background-color: white;
        box-shadow: 0px 4px 10px rgba(0,0,0,0.1);
        margin-bottom: 20px;
    }
    .title {
        font-size: 30px;
        font-weight: bold;
        color: #2c3e50;
    }
    </style>
""", unsafe_allow_html=True)

# -------------------- BUSINESS LOGIC --------------------
class BankApplication:
    bank_name = 'SBI'

    def __init__(self, name, age, account_number, mobile_number, balance):
        self.name = name
        self.age = age
        self.account_number = account_number
        self.mobile_number = mobile_number
        self.balance = balance

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            return f"✅ Withdrawn ₹{amount}"
        return "❌ Insufficient Balance"

    def deposit(self, amount):
        self.balance += amount
        return f"💰 Deposited ₹{amount}"

    def update_mob_num(self, new_num):
        self.mobile_number = new_num
        return f"📱 Updated to {new_num}"

    def check_balance(self):
        return self.balance


# -------------------- SESSION --------------------
if "account" not in st.session_state:
    st.session_state.account = None

# -------------------- SIDEBAR --------------------
st.sidebar.title("🏦 Navigation")
menu = st.sidebar.radio("Go to", ["Create Account", "Dashboard"])

# -------------------- CREATE ACCOUNT --------------------
if menu == "Create Account":
    st.markdown('<div class="title">✨ Create Your Account</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        name = st.text_input("👤 Name")
        age = st.number_input("🎂 Age", min_value=1)

    with col2:
        account_number = st.text_input("🏦 Account Number")
        mobile_number = st.text_input("📱 Mobile Number")

    balance = st.number_input("💵 Initial Balance", min_value=0)

    if st.button("🚀 Create Account"):
        st.session_state.account = BankApplication(
            name, age, account_number, mobile_number, balance
        )
        st.success("🎉 Account Created Successfully!")

# -------------------- DASHBOARD --------------------
elif menu == "Dashboard":
    if not st.session_state.account:
        st.warning("⚠️ Please create an account first!")
    else:
        acc = st.session_state.account

        st.markdown(f'<div class="title">👋 Welcome, {acc.name}</div>', unsafe_allow_html=True)

        # --------- METRICS ---------
        col1, col2, col3 = st.columns(3)

        col1.metric("💰 Balance", f"₹{acc.balance}")
        col2.metric("📱 Mobile", acc.mobile_number)
        col3.metric("🏦 Bank", acc.bank_name)

        st.markdown("---")

        # --------- ACTIONS ---------
        tab1, tab2, tab3, tab4 = st.tabs(["Deposit", "Withdraw", "Update Mobile", "Check Balance"])

        # Deposit
        with tab1:
            amt = st.number_input("Enter amount", min_value=0, key="dep")
            if st.button("Deposit"):
                msg = acc.deposit(amt)
                st.success(msg)

        # Withdraw
        with tab2:
            amt = st.number_input("Enter amount", min_value=0, key="with")
            if st.button("Withdraw"):
                msg = acc.withdraw(amt)
                if "❌" in msg:
                    st.error(msg)
                else:
                    st.success(msg)

        # Update Mobile
        with tab3:
            new_num = st.text_input("New Mobile Number")
            if st.button("Update"):
                msg = acc.update_mob_num(new_num)
                st.success(msg)

        # Check Balance
        with tab4:
            if st.button("Check Balance"):
                st.info(f"💰 Your Balance is ₹{acc.check_balance()}")