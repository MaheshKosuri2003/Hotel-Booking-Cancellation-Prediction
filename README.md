# 🏨 Hotel Booking Cancellation Prediction

App LINK:https://hotel-booking-cancellation-prediction-hxyaw3shkkwpqfodtosqlj.streamlit.app/

An end-to-end Data Science project that predicts whether a hotel booking will be cancelled before check-in using Machine Learning. The project includes Exploratory Data Analysis (EDA), data preprocessing, feature engineering, model training, evaluation, and deployment using Streamlit.

---

## 📌 Project Overview

Hotel booking cancellations cause significant revenue loss and resource planning issues for hotels. This project uses historical hotel booking data to predict whether a booking is likely to be cancelled.

The application allows users to:

- View hotel booking analytics
- Explore booking statistics
- Predict booking cancellation probability
- Understand cancellation risk through an interactive dashboard

---

# 📂 Project Structure

```
Hotel-Booking-Cancellation-Prediction/
│
├── app.py
├── hotel_booking.csv
├── hotel_bookings.ipynb
├── hotel_cancellation_model.pkl
├── model_features.pkl
├── requirements.txt
├── README.md



# 🚀 Features

### 📊 Data Analytics Dashboard

- Total Bookings
- Cancellation Rate
- Average Lead Time
- Booking Distribution

### 🤖 Machine Learning Prediction

Predicts whether a booking will be

- Cancelled
- Not Cancelled

along with

- Cancellation Probability
- Risk Indicator

---

# 📁 Dataset

The dataset contains hotel booking information including:

- Hotel Type
- Lead Time
- Deposit Type
- Market Segment
- Average Daily Rate (ADR)
- Special Requests
- Required Parking Spaces
- Booking Changes
- Booking Status (Target Variable)

Target Variable:

```
is_canceled

0 → Booking Confirmed
1 → Booking Cancelled
```

---

# ⚙️ Machine Learning Workflow

## 1. Data Collection

- Load hotel booking dataset

## 2. Exploratory Data Analysis

- Dataset overview
- Missing value analysis
- Statistical summary
- Booking trends
- Cancellation analysis

## 3. Data Cleaning

- Missing value handling
- Duplicate removal
- Feature formatting

## 4. Feature Engineering

- One-Hot Encoding
- Feature Selection
- Feature Alignment

## 5. Model Building

- Train/Test Split
- Model Training
- Performance Evaluation

## 6. Model Saving

- Trained Model (.pkl)
- Feature List (.pkl)

## 7. Deployment

Interactive Streamlit Web Application

---

# 🛠 Technologies Used

### Programming Language

- Python

### Libraries

- Pandas
- NumPy
- Scikit-learn
- Joblib
- Matplotlib
- Streamlit

---

# 📈 Model Inputs

The prediction model uses:

- Hotel Type
- Lead Time
- Deposit Type
- Market Segment
- Average Daily Rate
- Special Requests
- Parking Requirement
- Booking Changes

---

# 📊 Model Output

The application predicts:

- Booking Status
- Cancellation Probability

Example:

```
High Risk of Cancellation

Cancellation Probability:
87.5%
```

or

```
Booking Likely Confirmed

Cancellation Probability:
12.3%
```

---

# 💻 Installation

Clone the repository

```bash
git clone https://github.com/yourusername/Hotel-Booking-Cancellation-Prediction.git
```

Move into the project folder

```bash
cd Hotel-Booking-Cancellation-Prediction
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the Streamlit application

```bash
streamlit run app.py
```

---

# 📷 Application Preview

You can add screenshots here.

Example:

```
images/
    dashboard.png
    prediction.png
```

---

# 📌 Future Improvements

- Hyperparameter Tuning
- Model Explainability (SHAP)
- Cloud Deployment
- User Authentication
- Booking Recommendation System
- Real-time Prediction API

---

# 🎯 Learning Outcomes

Through this project, I gained hands-on experience in:

- Data Cleaning
- Exploratory Data Analysis
- Feature Engineering
- Machine Learning
- Model Evaluation
- Model Serialization
- Streamlit Deployment
- End-to-End Data Science Workflow

---

# 📜 License

This project is intended for educational and portfolio purposes.

---

# 👨‍💻 Author

**Kosuri Mahesh Goud**

Aspiring Data Scientist

- Python
- Machine Learning
- Data Analysis
- SQL
- Deep Learning
- Streamlit

