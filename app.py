import streamlit as st

# ---------- PAGE SETUP ----------
st.set_page_config(page_title="DataShield", page_icon="🔐")

st.title("🔐 DataShield")
st.subheader("Personal Data Health Monitor")
st.write("Check how exposed your personal data might be.")

# ---------- USER INPUT ----------
email = st.text_input("Enter your email address")
analyze = st.button("Analyze My Data Health")

# ---------- LOGIC ----------
def calculate_data_health(email):
    score = 100
    reasons = []
    actions = []

    email_length = len(email)
    domain = email.split("@")[-1] if "@" in email else ""

    # Email exposure risk
    score -= 15
    reasons.append("Email exposure risk detected")
    actions.append("Use a strong, unique password")

    # Domain-based risk (simulated)
    if domain in ["gmail.com", "yahoo.com", "hotmail.com"]:
        score -= 10
        reasons.append("Email used across multiple public platforms")
        actions.append("Enable two-factor authentication")

    # Length-based risk simulation
    risky_permissions = email_length % 6
    if risky_permissions > 2:
        score -= 10
        reasons.append("Multiple apps have sensitive permissions")
        actions.append("Review and remove unnecessary app permissions")

    if score < 0:
        score = 0

    return score, reasons, actions


# ---------- OUTPUT ----------
if analyze and email:
    score, reasons, actions = calculate_data_health(email)

    st.markdown("### 📊 Data Health Score")
    st.metric(label="Score", value=f"{score}/100")

    st.markdown("### ⚠️ Risk Factors")
    if reasons:
        for r in reasons:
            st.write("•", r)
    else:
        st.write("• No major risks detected")

    st.markdown("### ✅ Recommended Actions")
    if actions:
        for a in actions:
            st.write("•", a)
    else:
        st.write("• Keep maintaining good data hygiene")

elif analyze:
    st.warning("Please enter an email address.")
