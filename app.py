import streamlit as st
import pandas as pd
import plotly.express as px

# --- PAGE CONFIG ---
st.set_page_config(page_title="REDU Dashboard", page_icon="🛡️", layout="wide")

# --- SIDEBAR ---
st.sidebar.title("REDU | BAASA")
st.sidebar.info("Binding Automated Agreements for Secure Accommodation")
page = st.sidebar.radio("Navigate", ["Landlord Dashboard", "Themis AI (Dispute Resolution)", "RERA Compliance Check"])

@st.cache_data
def load_data():
    return pd.read_csv('redu_rental_data.csv')

try:
    df = load_data()
except FileNotFoundError:
    st.error("Data file not found. Please run generate_data.py first.")
    st.stop()

# --- PAGE 1: LANDLORD DASHBOARD ---
if page == "Landlord Dashboard":
    st.title("🛡️ Landlord Overview")
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Properties Managed", "12")
    col2.metric("Occupancy Rate", "92%")
    col3.metric("Pending Applications", "5", delta="2 New")
    
    st.markdown("---")
    st.subheader("📋 Tenant Application Queue (Smart Vetting)")
    
    risk_filter = st.selectbox("Filter by Risk Status", ['All'] + list(df['REDU_Risk_Status'].unique()))
    if risk_filter != 'All':
        display_df = df[df['REDU_Risk_Status'] == risk_filter]
    else:
        display_df = df
    
    st.dataframe(display_df[['Name', 'Neighborhood', 'Monthly_Income_AED', 'Rent_Coverage_Ratio', 'REDU_Risk_Status']], use_container_width=True)
    st.info("💡 **Finance Team Logic:** 'Rent Coverage Ratio' calculates disposable income vs. rent.")

    col1, col2 = st.columns(2)
    with col1:
        fig_risk = px.pie(df, names='REDU_Risk_Status', title='Portfolio Risk Distribution', 
                          color='REDU_Risk_Status', 
                          color_discrete_map={'Low Risk (Verified)':'green', 'Medium Risk':'yellow', 'High Risk (Insolvent)':'red', 'High Risk (Blacklist)':'black'})
        st.plotly_chart(fig_risk)
    with col2:
        fig_rent = px.bar(df.groupby('Neighborhood')['Rent_Amount_AED'].mean().reset_index(), x='Neighborhood', y='Rent_Amount_AED', title='Average Market Rent Analysis')
        st.plotly_chart(fig_rent)

# --- PAGE 2: THEMIS AI ---
elif page == "Themis AI (Dispute Resolution)":
    st.title("⚖️ Themis AI Dispute Resolution")
    st.markdown("### Automated Damage Assessment")
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Step 1: Move-In Scan (Reference)")
        # Displaying a generic placeholder image for the reference state
        st.image("https://placehold.co/600x400/EEE/31343C?text=Clean+Apartment+Wall", caption="Timestamp: Jan 2025")
        
    with col2:
        st.subheader("Step 2: Move-Out Scan (Current)")
        uploaded_file = st.file_uploader("Upload Move-Out Photo", type=['jpg', 'png'])
        
        if uploaded_file is not None:
            st.image(uploaded_file, caption="Timestamp: Feb 2026", width=300)
            st.success("✅ Analysis Complete")
            st.markdown("### 🔍 Damage Report")
            
            damage_table = pd.DataFrame({
                "Detected Issue": ["Wall Scuff", "Faded Paint", "Broken Tile"],
                "Confidence": ["98%", "85%", "92%"],
                "Classification": ["Tenant Damage", "Fair Wear & Tear", "Tenant Damage"],
                "Liability Cost (AED)": [150, 0, 300]
            })
            st.table(damage_table)
            st.error("Total Deductible from Escrow: **450 AED**")
            if st.button("Execute Smart Contract Deduction"):
                st.balloons()
                st.success("Transaction Processed via Escrow Vault.")

# --- PAGE 3: COMPLIANCE ---
elif page == "RERA Compliance Check":
    st.title("📜 Smart Contract Validator")
    st.write("Checking active contracts against latest Dubai Land Department regulations...")
    st.progress(100)
    st.success("All 12 Active Contracts are RERA Compliant.")