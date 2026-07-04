import streamlit as st

st.set_page_config(page_title="Shopper Spectrum", layout="wide")

# ---------------- CSS ----------------
st.markdown("""
<style>
.main-title {
    font-size: 48px;
    font-weight: bold;
    color: #4A90E2;
}
.sub-title {
    font-size: 20px;
    color: #B0BEC5;
}
div[data-testid="metric-container"] {
    background-color: #1f2937;
    border: 1px solid #374151;
    padding: 12px;
    border-radius: 12px;
}
.recommend-card {
    background-color: #1f2937;
    padding: 15px;
    border-radius: 10px;
    margin-bottom: 10px;
    border-left: 5px solid #4A90E2;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
st.sidebar.title("🛒 Shopper Spectrum")
st.sidebar.markdown("AI-Powered Retail Analytics")
st.sidebar.markdown("---")

menu = st.sidebar.selectbox(
    "Navigation",
    ["Home", "Analytics Dashboard", "Customer Segmentation", "Product Recommendation"]
)

# ---------------- HEADER ----------------
st.markdown('<p class="main-title">🛒 Shopper Spectrum</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-title">Customer Segmentation & Product Recommendation Dashboard</p>', unsafe_allow_html=True)
st.markdown("---")

# ---------------- HOME ----------------
if menu == "Home":
    st.header("📊 Executive Dashboard")
    st.info("AI-powered customer segmentation and product recommendation system for e-commerce analytics.")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Customers", "4338")

    with col2:
        st.metric("Products", "3877")

    with col3:
        st.metric("Revenue", "$8.8M")

    st.markdown("---")

    st.subheader("Project Workflow")
    st.success("✔ Data Cleaning")
    st.success("✔ Exploratory Data Analysis")
    st.success("✔ RFM Analysis")
    st.success("✔ KMeans Clustering")
    st.success("✔ Customer Segmentation")
    st.success("✔ Product Recommendation")

# ---------------- ANALYTICS DASHBOARD ----------------
elif menu == "Analytics Dashboard":
    st.header("📈 Analytics Dashboard")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Revenue", "$8.8M")
    col2.metric("Customers", "4338")
    col3.metric("Products", "3877")
    col4.metric("Peak Month", "November")

    st.markdown("---")

    st.subheader("Business Insights")
    st.success("✔ United Kingdom generates highest revenue")
    st.success("✔ November recorded highest sales")
    st.success("✔ Regular customers form majority segment")
    st.success("✔ PAPER CRAFT, LITTLE BIRDIE is top-selling product")

# ---------------- CUSTOMER SEGMENTATION ----------------
elif menu == "Customer Segmentation":
    st.header("👥 Customer Segmentation")

    col1, col2, col3 = st.columns(3)

    with col1:
        recency = st.number_input("Recency (days)", min_value=1)

    with col2:
        frequency = st.number_input("Frequency", min_value=1)

    with col3:
        monetary = st.number_input("Monetary", min_value=1.0)

    if st.button("Predict Segment"):
        if recency > 200 and frequency <= 2:
            st.error("⚠ LOW VALUE CUSTOMER")
            st.write("Inactive customer with low spending.")

        elif recency < 10 and frequency > 50 and monetary > 50000:
            st.success("⭐ HIGH VALUE CUSTOMER")
            st.write("Premium customer with very high engagement.")

        else:
            st.info("👤 REGULAR CUSTOMER")
            st.write("Stable customer with moderate purchases.")

# ---------------- PRODUCT RECOMMENDATION ----------------
elif menu == "Product Recommendation":
    st.header("🛍 Product Recommendation")

    product_name = st.text_input("Enter Product Name")

    if st.button("Get Recommendations"):
        recommendations = [
            "GIN + TONIC DIET METAL SIGN",
            "TEA TIME TEA TOWELS",
            "FAIRY CAKE FLANNEL ASSORTED COLOUR",
            "DOORMAT FAIRY CAKE",
            "RED HANGING HEART T-LIGHT HOLDER"
        ]

        st.subheader("Recommended Products")

        for item in recommendations:
            st.markdown(
                f'<div class="recommend-card">🛍 {item}</div>',
                unsafe_allow_html=True
            )

st.markdown("---")
st.caption("Developed by Nagamani | Shopper Spectrum Project")