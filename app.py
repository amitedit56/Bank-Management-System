import streamlit as st
import json
import random
import string
from pathlib import Path

DB = "data.json"

# -------------------- Utilities --------------------
def load_data():
    if Path(DB).exists():
        with open(DB, "r") as f:
            return json.load(f)
    return []

def save_data(data):
    with open(DB, "w") as f:
        json.dump(data, f, indent=4)

def generate_account():
    return "".join(random.choices(string.ascii_uppercase + string.digits, k=16))

def get_user(acc, pin):
    data = load_data()
    for user in data:
        if user["accountNo"] == acc and user["pin"] == pin:
            return user, data
    return None, data

# -------------------- UI --------------------
st.set_page_config("Bank App", "🏦")
st.title("🏦 Bank Management System")

menu = st.sidebar.radio(
    "Select Option",
    [
        "Create Account",
        "Check Balance",
        "Deposit Money",
        "Withdraw Money",
        "View Account",
        "Update Account",
        "Delete Account"
    ],
    key="menu"
)

# ---------------- CREATE ACCOUNT ----------------
if menu == "Create Account":
    st.subheader("Create Account")

    name = st.text_input("Name", key="ca_name")
    age = st.text_input("Age", key="ca_age")
    email = st.text_input("Email", key="ca_email")
    mobile = st.text_input("Mobile Number", key="ca_mobile")
    pin = st.text_input("4 Digit PIN", type="password", key="ca_pin")
    cnf = st.text_input("Confirm PIN", type="password", key="ca_cnf")

    if st.button("Create Account"):
        if not age.isdigit() or int(age) < 12:
            st.error("Enter valid age (12+)")
        elif not mobile.isdigit() or len(mobile) != 10:
            st.error("Mobile must be 10 digits")
        elif pin != cnf:
            st.error("PIN not matched")
        elif not pin.isdigit() or len(pin) != 4:
            st.error("PIN must be 4 digits")
        else:
            data = load_data()
            acc = generate_account()
            data.append({
                "name": name,
                "age": int(age),
                "email": email,
                "mobileNo": mobile,
                "pin": int(pin),
                "accountNo": acc,
                "balance": 0
            })
            save_data(data)
            st.success("Account Created Successfully 🎉")
            st.info(f"Account Number: {acc}")
            st.session_state.clear()

# ---------------- CHECK BALANCE ----------------
elif menu == "Check Balance":
    acc = st.text_input("Account Number", key="cb_acc")
    pin = st.text_input("PIN", type="password", key="cb_pin")

    if st.button("Check Balance"):
        if not pin.isdigit():
            st.error("Invalid PIN")
        else:
            user, _ = get_user(acc, int(pin))
            if not user:
                st.error("Invalid account or PIN")
            else:
                st.success(f"Balance: ₹{user['balance']}")
                st.session_state.clear()

# ---------------- DEPOSIT ----------------
elif menu == "Deposit Money":
    acc = st.text_input("Account Number", key="dp_acc")
    pin = st.text_input("PIN", type="password", key="dp_pin")
    amt = st.text_input("Amount", key="dp_amt")

    if st.button("Deposit"):
        if not pin.isdigit() or not amt.isdigit() or int(amt) <= 0:
            st.error("Enter valid details")
        else:
            user, data = get_user(acc, int(pin))
            if not user:
                st.error("Invalid account or PIN")
            else:
                user["balance"] += int(amt)
                save_data(data)
                st.success("Amount Deposited Successfully")
                st.session_state.clear()

# ---------------- WITHDRAW ----------------
elif menu == "Withdraw Money":
    acc = st.text_input("Account Number", key="wd_acc")
    pin = st.text_input("PIN", type="password", key="wd_pin")
    amt = st.text_input("Amount", key="wd_amt")

    if st.button("Withdraw"):
        if not pin.isdigit() or not amt.isdigit() or int(amt) <= 0:
            st.error("Enter valid details")
        else:
            user, data = get_user(acc, int(pin))
            if not user:
                st.error("Invalid account or PIN")
            elif int(amt) > user["balance"]:
                st.error("Insufficient Balance")
            else:
                user["balance"] -= int(amt)
                save_data(data)
                st.success("Withdrawal Successful")
                st.session_state.clear()

# ---------------- VIEW ACCOUNT ----------------
elif menu == "View Account":
    acc = st.text_input("Account Number", key="va_acc")
    pin = st.text_input("PIN", type="password", key="va_pin")

    if st.button("View Details"):
        if pin.isdigit():
            user, _ = get_user(acc, int(pin))
            if user:
                st.json(user)
            else:
                st.error("Invalid account or PIN")
        else:
            st.error("Invalid PIN")

# ---------------- UPDATE ACCOUNT ----------------
elif menu == "Update Account":
    acc = st.text_input("Account Number", key="ua_acc")
    old_pin = st.text_input("Current PIN", type="password", key="ua_old")

    if old_pin.isdigit():
        user, data = get_user(acc, int(old_pin))
    else:
        user = None

    if user:
        name = st.text_input("Name", user["name"], key="ua_name")
        email = st.text_input("Email", user["email"], key="ua_email")
        mobile = st.text_input("Mobile", user["mobileNo"], key="ua_mobile")
        new_pin = st.text_input("New PIN", type="password", key="ua_new")
        cnf = st.text_input("Confirm New PIN", type="password", key="ua_cnf")

        if st.button("Update"):
            if new_pin != cnf or not new_pin.isdigit() or len(new_pin) != 4:
                st.error("PIN mismatch or invalid")
            else:
                user.update({
                    "name": name,
                    "email": email,
                    "mobileNo": mobile,
                    "pin": int(new_pin)
                })
                save_data(data)
                st.success("Account Updated")
                st.session_state.clear()

# ---------------- DELETE ACCOUNT ----------------
elif menu == "Delete Account":
    acc = st.text_input("Account Number", key="da_acc")
    pin = st.text_input("PIN", type="password", key="da_pin")

    if st.button("Delete Account"):
        if pin.isdigit():
            user, data = get_user(acc, int(pin))
            if user:
                data.remove(user)
                save_data(data)
                st.success("Account Deleted")
                st.session_state.clear()
            else:
                st.error("Invalid account or PIN")
        else:
            st.error("Invalid PIN")
