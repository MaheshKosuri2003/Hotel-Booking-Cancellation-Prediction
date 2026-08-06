import streamlit as st
import pandas as pd
import numpy as np
import joblib

st.set_page_config(page_title="Hotel Booking Analytics", layout="wide")

@st.cache_data
def load_data():
    return pd.read_csv("hotel_booking.csv")

df = load_data()

st.title("🏨 Hotel Booking Demand & Cancellation Predictor")

tab1, tab2 = st.tabs(["📊 Data Analytics", "🔮 Predict Cancellation"])

with tab1:
    st.header("Exploratory Data Analysis")
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Bookings", f"{len(df):,}")
    col2.metric("Cancellation Rate", f"{(df['is_canceled'].mean()*100):.1f}%")
    col3.metric("Avg Lead Time", f"{df['lead_time'].mean():.0f} days")
    
    st.subheader("Booking Distribution")
    st.bar_chart(df['hotel'].value_counts())

with tab2:
    st.header("Predict Booking Cancellation")
    
    # Input Form
    with st.form("prediction_form"):
        col_a, col_b = st.columns(2)
        with col_a:
            hotel = st.selectbox("Hotel Type", df['hotel'].unique())
            lead_time = st.number_input("Lead Time (days)", min_value=0, value=30)
            deposit_type = st.selectbox("Deposit Type", df['deposit_type'].unique())
            adr = st.number_input("Average Daily Rate (ADR)", min_value=0.0, value=100.0)
        with col_b:
            market_segment = st.selectbox("Market Segment", df['market_segment'].unique())
            special_requests = st.slider("Special Requests", 0, 5, 0)
            parking = st.selectbox("Required Parking Spaces", [0, 1])
            booking_changes = st.number_input("Booking Changes", min_value=0, value=0)
            
        submit = st.form_submit_button("Predict")

    # OUTSIDE THE FORM
    if submit:
        # 1. Load saved model and saved feature list
        model = joblib.load('hotel_cancellation_model.pkl')
        model_features = joblib.load('model_features.pkl')
        
        # 2. Build a raw input dataframe from the user's form inputs
        raw_input = pd.DataFrame([{
            'hotel': hotel,
            'lead_time': lead_time,
            'deposit_type': deposit_type,
            'adr': adr,
            'market_segment': market_segment,
            'total_of_special_requests': special_requests,
            'required_car_parking_spaces': parking,
            'booking_changes': booking_changes
        }])
        
        # 3. One-hot encode the inputs
        input_encoded = pd.get_dummies(raw_input)
        
        # 4. Reindex columns so it matches model training features exactly
        input_encoded = input_encoded.reindex(columns=model_features, fill_value=0)
        
        # 5. Make Prediction
        prediction = model.predict(input_encoded)[0]
        probability = model.predict_proba(input_encoded)[0][1]
        
        # 6. Display Results in Streamlit
        st.markdown("---")
        st.subheader("Prediction Result")
        
        col_res1, col_res2 = st.columns(2)
        
        with col_res1:
            if prediction == 1:
                st.error("⚠️ **High Risk of Cancellation**")
            else:
                st.success("✅ **Booking Likely Confirmed (Low Risk)**")
                
        with col_res2:
            st.metric(
                label="Cancellation Probability", 
                value=f"{probability * 100:.1f}%"
            )
            
        st.progress(float(probability))