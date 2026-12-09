
import streamlit as st
import requests

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Indian Urban Real Estate Price Prediction",
    page_icon="🏡",
    layout="wide"
)

# =====================================================
# FASTAPI CONFIGURATION - CORRECTED
# =====================================================

BASE_URL = "https://indian-urban-house-price-prediction-murex.vercel.app"

API_URL = BASE_URL + "/predict"
AI_URL = BASE_URL + "/ai-insights"

# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}
.hero {
    background: linear-gradient(120deg, #172554, #2563eb);
    padding: 30px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}
.hero h1 {
    color: white;
    font-size: 32px;
}
.hero p {
    color: #dbeafe;
    font-size: 16px;
}
.section-heading {
    color: #1e3a8a;
    font-size: 23px;
    font-weight: 700;
    padding: 12px 0;
}
.result-card {
    background: linear-gradient(120deg, #eff6ff, #dbeafe);
    padding: 25px;
    border-radius: 15px;
    text-align: center;
    border: 1px solid #bfdbfe;
}
.result-price {
    color: #1d4ed8;
    font-size: 32px;
    font-weight: bold;
}
.result-label {
    color: #475569;
    font-size: 15px;
}
.ai-card {
    background: #f5f3ff;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #ddd6fe;
}
.footer {
    text-align: center;
    color: #64748b;
    padding: 25px;
    font-size: 13px;
}
</style>
""", unsafe_allow_html=True)

# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.title("🏡 Property Predictor")
st.sidebar.markdown("---")

st.sidebar.markdown("### 📊 Project Overview")
st.sidebar.write("**Project:** Indian Urban Real Estate Price Prediction")
st.sidebar.write("**ML Model:** Saved Regression Model")
st.sidebar.write("**Dataset:** 100,000 Properties")
st.sidebar.write("**Backend:** FastAPI")
st.sidebar.write("**LLM:** Gemini AI")
st.sidebar.write("**Frontend:** Streamlit")

st.sidebar.markdown("---")
st.sidebar.markdown("### 💡 How to Use")
st.sidebar.write("1. Enter property details.")
st.sidebar.write("2. Click Predict Property Price.")
st.sidebar.write("3. View the ML-predicted price.")
st.sidebar.write("4. Generate Gemini AI insights.")

st.sidebar.markdown("---")
st.sidebar.info("Prediction API: " + API_URL)

# =====================================================
# PAGE HEADER
# =====================================================

st.markdown("""
<div class="hero">
    <h1>🏡 Indian Urban Real Estate Price Prediction</h1>
    <p>Smart Machine Learning Based Real Estate Price Estimation</p>
    <p>Predict property prices and understand property value using Gemini AI.</p>
</div>
""", unsafe_allow_html=True)

info1, info2, info3 = st.columns(3)

with info1:
    st.info("🏙️ 10 Indian Cities")

with info2:
    st.info("🤖 Machine Learning Prediction")

with info3:
    st.info("✨ Gemini AI Insights")

st.markdown("---")

# =====================================================
# API CONNECTION CHECK
# =====================================================

with st.sidebar.expander("🔌 Backend Status"):
    try:
        health = requests.get(BASE_URL + "/", timeout=30)

        if health.status_code == 200:
            health_data = health.json()
            st.success("FastAPI Connected")

            st.write(
                "ML Model:",
                "Available" if health_data.get("ml_model_loaded") else "Not Loaded"
            )

            st.write(
                "Gemini:",
                "Configured" if health_data.get("gemini_api_configured") else "Not Configured"
            )
        else:
            st.error(f"Backend Status: {health.status_code}")

    except requests.exceptions.RequestException as e:
        st.error(f"Backend connection failed: {e}")

# =====================================================
# PROPERTY INPUT FORM
# =====================================================

st.markdown(
    '<p class="section-heading">📝 Enter Property Details</p>',
    unsafe_allow_html=True
)

with st.form("house_prediction_form"):

    # BASIC PROPERTY INFORMATION

    with st.expander("📍 Basic Property Information", expanded=True):

        c1, c2, c3 = st.columns(3)

        with c1:
            Property_ID = st.text_input("Property ID", "PROP-000001")

            City = st.selectbox(
                "City",
                [
                    "Kolkata", "Ahmedabad", "Bangalore",
                    "Delhi", "Mumbai", "Pune", "Chennai",
                    "Chandigarh", "Hyderabad", "Jaipur"
                ]
            )

        with c2:
            Locality_Type = st.selectbox(
                "Locality Type",
                ["Mid-Range", "Affordable", "Premium"]
            )

            Property_Type = st.selectbox(
                "Property Type",
                ["Apartment", "Independent House", "Villa", "Builder Floor"]
            )

        with c3:
            BHK = st.number_input("BHK", 1, 6, 2)
            Bathrooms = st.number_input("Bathrooms", 1, 7, 2)

        c1, c2 = st.columns(2)

        with c1:
            Distance_to_Metro_km = st.number_input(
                "Distance to Metro (km)", 0.1, 25.0, 2.0
            )

        with c2:
            Distance_to_City_Center_km = st.number_input(
                "Distance to City Center (km)", 0.2, 40.0, 5.0
            )

    # PROPERTY SIZE AND STRUCTURE

    with st.expander("📐 Property Size and Structure", expanded=True):

        c1, c2, c3 = st.columns(3)

        with c1:
            Super_Area_SqFt = st.number_input(
                "Super Area (SqFt)", 250.0, 3941.9, 1000.0
            )

            Carpet_Area_SqFt = st.number_input(
                "Carpet Area (SqFt)", 166.4, 3259.2, 800.0
            )

        with c2:
            Floor_Number = st.number_input(
                "Floor Number", 0, 30, 2
            )

            Total_Floors = st.number_input(
                "Total Floors", 1, 35, 5
            )

        with c3:
            Age_of_Property = st.number_input(
                "Property Age", 0, 40, 5
            )

            Furnishing_Status = st.selectbox(
                "Furnishing Status",
                ["Semi-Furnished", "Unfurnished", "Furnished"]
            )

    # AMENITIES AND FACILITIES

    with st.expander("🛋️ Amenities and Facilities", expanded=True):

        c1, c2, c3 = st.columns(3)

        with c1:
            Parking = st.selectbox(
                "Parking", [1, 0],
                format_func=lambda x: "Yes" if x == 1 else "No"
            )

            Lift_Available = st.selectbox(
                "Lift Available", [1, 0],
                format_func=lambda x: "Yes" if x == 1 else "No"
            )

            Gated_Community = st.selectbox(
                "Gated Community", [1, 0],
                format_func=lambda x: "Yes" if x == 1 else "No"
            )

            Balcony_Count = st.number_input(
                "Balcony Count", 0, 4, 2
            )

        with c2:
            Water_Supply = st.selectbox(
                "Water Supply",
                ["Corporation", "Both", "Borewell"]
            )

            Power_Backup = st.selectbox(
                "Power Backup",
                ["None", "Full", "Partial"]
            )

            Security = st.selectbox(
                "Security", [1, 0],
                format_func=lambda x: "Yes" if x == 1 else "No"
            )

            Gym_Available = st.selectbox(
                "Gym Available", [1, 0],
                format_func=lambda x: "Yes" if x == 1 else "No"
            )

        with c3:
            Swimming_Pool = st.selectbox(
                "Swimming Pool", [0, 1],
                format_func=lambda x: "Yes" if x == 1 else "No"
            )

            Clubhouse = st.selectbox(
                "Clubhouse", [0, 1],
                format_func=lambda x: "Yes" if x == 1 else "No"
            )

            Children_Play_Area = st.selectbox(
                "Children Play Area", [1, 0],
                format_func=lambda x: "Yes" if x == 1 else "No"
            )

            Park_Nearby = st.selectbox(
                "Park Nearby", [1, 0],
                format_func=lambda x: "Yes" if x == 1 else "No"
            )

    # LOCATION AND CONNECTIVITY

    with st.expander("📍 Location and Connectivity", expanded=True):

        c1, c2, c3 = st.columns(3)

        with c1:
            Hospital_Distance_km = st.number_input(
                "Hospital Distance (km)", 0.0, 23.33, 2.0
            )

            School_Distance_km = st.number_input(
                "School Distance (km)", 0.0, 19.53, 2.0
            )

        with c2:
            Shopping_Mall_Distance_km = st.number_input(
                "Shopping Mall Distance (km)", 0.01, 29.65, 3.0
            )

            Road_Width_ft = st.number_input(
                "Road Width (ft)", 12, 80, 30
            )

        with c3:
            Nearby_Metro = st.selectbox(
                "Nearby Metro", [1, 0],
                format_func=lambda x: "Yes" if x == 1 else "No"
            )

            Near_Main_Road = st.selectbox(
                "Near Main Road", [1, 0],
                format_func=lambda x: "Yes" if x == 1 else "No"
            )

    # OTHER PROPERTY DETAILS

    with st.expander("🏢 Other Property Details", expanded=True):

        c1, c2, c3 = st.columns(3)

        with c1:
            Facing = st.selectbox(
                "Facing",
                [
                    "North", "East", "North-East",
                    "West", "South", "South-East"
                ]
            )

            Ownership_Type = st.selectbox(
                "Ownership Type",
                ["Leasehold", "Co-operative", "Freehold"]
            )

            Construction_Status = st.selectbox(
                "Construction Status",
                ["Ready to Move", "Under Construction"]
            )

        with c2:
            Transaction_Type = st.selectbox(
                "Transaction Type", ["New", "Resale"]
            )

            Air_Quality_Index = st.number_input(
                "Air Quality Index", 25, 300, 100
            )

            Noise_Level_dB = st.number_input(
                "Noise Level (dB)", 25.0, 95.0, 50.0
            )

        with c3:
            Green_Cover_Percent = st.number_input(
                "Green Cover (%)", 2.0, 65.0, 30.0
            )

            Property_Tax_Annual_INR = st.number_input(
                "Annual Property Tax (INR)", 3002, 79999, 10000
            )

            Maintenance_Monthly_INR = st.number_input(
                "Monthly Maintenance (INR)", 500, 17999, 2000
            )

        Price_Per_SqFt_INR = st.number_input(
            "Price Per SqFt (INR)", 524.97, 38708.0, 5000.0
        )

    st.markdown("---")
    st.markdown("### 🚀 Ready to Estimate Your Property Price?")

    submitted = st.form_submit_button(
        "🔮 Predict Property Price",
        use_container_width=True
    )

# =====================================================
# ML PREDICTION + GEMINI AI INSIGHTS
# =====================================================

if submitted:

    property_data = {
        "Property_ID": Property_ID,
        "City": City,
        "Locality_Type": Locality_Type,
        "Distance_to_Metro_km": Distance_to_Metro_km,
        "Distance_to_City_Center_km": Distance_to_City_Center_km,
        "Property_Type": Property_Type,
        "BHK": BHK,
        "Bathrooms": Bathrooms,
        "Super_Area_SqFt": Super_Area_SqFt,
        "Carpet_Area_SqFt": Carpet_Area_SqFt,
        "Floor_Number": Floor_Number,
        "Total_Floors": Total_Floors,
        "Age_of_Property": Age_of_Property,
        "Furnishing_Status": Furnishing_Status,
        "Parking": Parking,
        "Lift_Available": Lift_Available,
        "Gated_Community": Gated_Community,
        "Balcony_Count": Balcony_Count,
        "Water_Supply": Water_Supply,
        "Power_Backup": Power_Backup,
        "Security": Security,
        "Gym_Available": Gym_Available,
        "Swimming_Pool": Swimming_Pool,
        "Clubhouse": Clubhouse,
        "Children_Play_Area": Children_Play_Area,
        "Park_Nearby": Park_Nearby,
        "Hospital_Distance_km": Hospital_Distance_km,
        "School_Distance_km": School_Distance_km,
        "Shopping_Mall_Distance_km": Shopping_Mall_Distance_km,
        "Road_Width_ft": Road_Width_ft,
        "Facing": Facing,
        "Ownership_Type": Ownership_Type,
        "Construction_Status": Construction_Status,
        "Transaction_Type": Transaction_Type,
        "Nearby_Metro": Nearby_Metro,
        "Near_Main_Road": Near_Main_Road,
        "Air_Quality_Index": Air_Quality_Index,
        "Noise_Level_dB": Noise_Level_dB,
        "Green_Cover_Percent": Green_Cover_Percent,
        "Property_Tax_Annual_INR": Property_Tax_Annual_INR,
        "Maintenance_Monthly_INR": Maintenance_Monthly_INR,
        "Price_Per_SqFt_INR": Price_Per_SqFt_INR
    }

    # ---------------------------------------------
    # STEP 1: ML PREDICTION
    # ---------------------------------------------

    try:
        with st.spinner("🏠 ML model is predicting the property price..."):

            prediction_response = requests.post(
                API_URL,
                json=property_data,
                timeout=90
            )

        if prediction_response.status_code != 200:
            st.error(
                f"Prediction API Error ({prediction_response.status_code}): "
                f"{prediction_response.text}"
            )
            st.stop()

        prediction_result = prediction_response.json()

        predicted_price = prediction_result[
            "predicted_price_in_lakhs"
        ]

        predicted_price_inr = prediction_result[
            "predicted_price_in_INR"
        ]

        # -----------------------------------------
        # DISPLAY ML PREDICTION
        # -----------------------------------------

        st.markdown("---")
        st.markdown(
            '<p class="section-heading">🎯 ML Prediction Results</p>',
            unsafe_allow_html=True
        )

        st.success("Property price prediction completed!")

        st.markdown(
            '<div class="result-card">'
            '<div class="result-label">ESTIMATED PROPERTY PRICE</div>'
            '<div class="result-price">₹ {:,.2f} Lakhs</div>'
            '</div>'.format(predicted_price),
            unsafe_allow_html=True
        )

        st.write("")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Estimated Price in Lakhs",
                "₹ {:,.2f}".format(predicted_price)
            )

        with col2:
            st.metric(
                "Estimated Price in INR",
                "₹ {:,.2f}".format(predicted_price_inr)
            )

        # -----------------------------------------
        # PROPERTY SUMMARY
        # -----------------------------------------

        st.markdown("---")
        st.markdown("### 🏡 Property Summary")

        s1, s2, s3, s4 = st.columns(4)

        with s1:
            st.metric("City", City)

        with s2:
            st.metric("Property Type", Property_Type)

        with s3:
            st.metric("BHK", BHK)

        with s4:
            st.metric("Area", "{:,.0f} SqFt".format(Super_Area_SqFt))

        # -----------------------------------------
        # STEP 2: GEMINI AI INSIGHTS
        # -----------------------------------------

        st.markdown("---")
        st.markdown(
            '<p class="section-heading">✨ Gemini AI-Powered Property Insights</p>',
            unsafe_allow_html=True
        )

        st.caption(
            "Gemini analyzes your property details and ML-predicted price."
        )

        insight_payload = {
            "property_details": property_data,
            "predicted_price_in_lakhs": predicted_price
        }

        try:
            with st.spinner(
                "🤖 Gemini AI is analyzing your property..."
            ):

                ai_response = requests.post(
                    AI_URL,
                    json=insight_payload,
                    timeout=120
                )

            if ai_response.status_code == 200:

                ai_result = ai_response.json()

                st.success("AI property analysis generated successfully!")

                st.markdown(
                    '<div class="ai-card">'
                    '<b>🤖 AI Property Analysis</b>'
                    '</div>',
                    unsafe_allow_html=True
                )

                st.markdown(
                    ai_result.get(
                        "ai_insights",
                        "AI insights were not returned."
                    )
                )

                st.info(
                    "This is AI-generated guidance based on the "
                    "provided property details. It is not a professional "
                    "property valuation or verified market analysis."
                )

            else:
                st.warning(
                    f"Gemini AI Insights Error ({ai_response.status_code}): "
                    f"{ai_response.text}"
                )

        except requests.exceptions.Timeout:
            st.warning(
                "Gemini request timed out. Your ML prediction is available, "
                "but AI insights could not be generated. Please try again."
            )

        except requests.exceptions.RequestException as ai_error:
            st.warning(
                "Could not connect to Gemini AI endpoint: " + str(ai_error)
            )

        except Exception as ai_error:
            st.warning(
                "AI Insights could not be displayed: " + str(ai_error)
            )

    # ---------------------------------------------
    # PREDICTION API ERROR HANDLING
    # ---------------------------------------------

    except requests.exceptions.Timeout:
        st.error(
            "Prediction request timed out. Please try again."
        )

    except requests.exceptions.ConnectionError:
        st.error(
            "Unable to connect to FastAPI. "
            "Please check your deployed backend."
        )

    except requests.exceptions.RequestException as e:
        st.error("API Request Error: " + str(e))

    except Exception as e:
        st.error("An error occurred: " + str(e))

# =====================================================
# FOOTER
# =====================================================

st.markdown("---")

st.markdown("""
<div class="footer">
    🏡 Indian Urban Real Estate Price Prediction
    <br>
    Machine Learning + FastAPI + Gemini AI + Streamlit
    <br>
    AI-generated property insights with ML-based price estimation
</div>
""", unsafe_allow_html=True)
