import streamlit as st
import pandas as pd
import numpy as np
import joblib

# =========================================================
# PAGE SETTINGS
# =========================================================
st.set_page_config(
    page_title="StockVision AI",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# BEAUTIFUL CSS DESIGN
# =========================================================
st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        135deg,
        #06111f 0%,
        #0b1f33 50%,
        #102a43 100%
    );
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

/* Main Hero */
.hero {
    padding: 45px;
    border-radius: 25px;

    background:
    linear-gradient(
        90deg,
        rgba(0,0,0,0.85),
        rgba(0,0,0,0.30)
    ),
    url(
    "https://images.unsplash.com/photo-1611974789855-9c2a0a7236a3"
    );

    background-size: cover;
    background-position: center;

    box-shadow:
    0px 20px 50px rgba(0,0,0,0.40);

    margin-bottom: 30px;
}

.hero h1 {
    font-size: 55px;
    font-weight: 800;
    color: white;
}

.hero p {
    font-size: 19px;
    color: #dbeafe;
    max-width: 700px;
}

/* Cards */
.card {

    padding: 25px;

    border-radius: 20px;

    background:
    rgba(255,255,255,0.06);

    border:
    1px solid rgba(255,255,255,0.12);

    box-shadow:
    0px 15px 35px rgba(0,0,0,0.20);

    margin-bottom: 15px;
}

.card-title {

    font-size: 14px;

    color: #94a3b8;

    text-transform: uppercase;

    letter-spacing: 1px;
}

.card-value {

    font-size: 25px;

    font-weight: bold;

    color: white;

    margin-top: 10px;
}

/* Prediction box */
.prediction {

    padding: 30px;

    border-radius: 20px;

    background:
    linear-gradient(
        135deg,
        rgba(16,185,129,0.15),
        rgba(59,130,246,0.15)
    );

    border:
    1px solid rgba(16,185,129,0.30);

    text-align: center;
}

/* Button */
div.stButton > button {

    width: 100%;

    height: 55px;

    border-radius: 15px;

    font-size: 17px;

    font-weight: bold;
}

/* Sidebar */
[data-testid="stSidebar"] {

    background:
    linear-gradient(
        180deg,
        #06111f,
        #0b1f33
    );
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# LOAD MODEL
# =========================================================
@st.cache_resource
def load_model():

    model = joblib.load(
        r"C:\\stock market\\stock_prediction_model.pkl"
    )

    return model


try:

    model = load_model()

    model_loaded = True

except Exception as e:

    model_loaded = False

    st.error(
        "Model could not be loaded. "
        "Make sure stock_linear_regression_model.pkl "
        "is in the same folder as app.py"
    )

    st.error(e)


# =========================================================
# MONEY FORMAT FUNCTION
# =========================================================
def format_money(value):

    value = float(value)

    if value >= 1_000_000_000_000:

        return f"${value / 1_000_000_000_000:,.2f} Trillion"

    elif value >= 1_000_000_000:

        return f"${value / 1_000_000_000:,.2f} Billion"

    elif value >= 1_000_000:

        return f"${value / 1_000_000:,.2f} Million"

    else:

        return f"${value:,.2f}"


# =========================================================
# SIDEBAR
# =========================================================
with st.sidebar:

    st.title("📈 StockVision AI")

    st.caption(
        "Machine Learning Stock Analytics"
    )

    st.divider()

    page = st.radio(

        "Navigation",

        [
            "🏠 Home",
            "🔮 Stock Prediction",
            "📊 Scenario Analysis",
            "📁 Batch Prediction",
            "ℹ️ About Model"
        ]
    )

    st.divider()

    if model_loaded:

        st.success(
            "🟢 Model Loaded"
        )

    else:

        st.error(
            "🔴 Model Not Loaded"
        )

    st.info(
        """
        **Algorithm**

        Linear Regression

        **Input**

        Revenue TTM

        **Prediction**

        Market Capitalization
        """
    )

    st.warning(
        "Educational ML project only. "
        "Not financial advice."
    )


# =========================================================
# HERO SECTION
# =========================================================
st.markdown(
"""
<div class="hero">

<h1>
📈 StockVision AI
</h1>

<p>

A modern Machine Learning application
for predicting company market capitalization
using financial revenue data and
Linear Regression.

</p>

</div>
""",

unsafe_allow_html=True
)


# =========================================================
# HOME PAGE
# =========================================================
if page == "🏠 Home":

    col1, col2, col3 = st.columns(3)

    with col1:

        st.markdown(
        """
        <div class="card">

        <div class="card-title">
        Machine Learning Model
        </div>

        <div class="card-value">
        🤖 Linear Regression
        </div>

        </div>
        """,
        unsafe_allow_html=True
        )

    with col2:

        st.markdown(
        """
        <div class="card">

        <div class="card-title">
        Input Feature
        </div>

        <div class="card-value">
        💵 Revenue TTM
        </div>

        </div>
        """,
        unsafe_allow_html=True
        )

    with col3:

        st.markdown(
        """
        <div class="card">

        <div class="card-title">
        Prediction Target
        </div>

        <div class="card-value">
        📊 Market Cap
        </div>

        </div>
        """,
        unsafe_allow_html=True
        )


    st.header(
        "🚀 How the System Works"
    )


    col1, col2, col3 = st.columns(3)


    with col1:

        st.markdown(
        """
        ### 1️⃣ Enter Revenue

        Enter the company's
        **Revenue TTM**
        financial information.
        """
        )


    with col2:

        st.markdown(
        """
        ### 2️⃣ Machine Learning

        The trained
        **Linear Regression model**
        analyzes the input.
        """
        )


    with col3:

        st.markdown(
        """
        ### 3️⃣ Prediction

        The system predicts
        the company's estimated
        **Market Capitalization**.
        """
        )


    st.header(
        "📊 Machine Learning Flow"
    )

    st.markdown(
    """

    ### 💵 Revenue TTM

    ↓

    ### 🤖 Linear Regression Model

    ↓

    ### 📈 Predicted Market Cap

    """
    )


# =========================================================
# STOCK PREDICTION PAGE
# =========================================================
elif page == "🔮 Stock Prediction":

    st.header(
        "🔮 Market Cap Prediction"
    )

    col1, col2 = st.columns(
        [1, 1]
    )


    with col1:

        st.subheader(
            "🏢 Company Financial Data"
        )

        revenue = st.number_input(

            "Enter Revenue TTM (USD)",

            min_value=0.0,

            value=1_000_000_000.0,

            step=100_000_000.0,

            format="%.2f"
        )


        st.info(
            "Revenue Entered: "
            + format_money(revenue)
        )


        predict_button = st.button(

            "✨ Predict Market Cap",

            type="primary"
        )


    with col2:

        st.subheader(
            "📈 Prediction Result"
        )


        if predict_button:

            if model_loaded:

                try:

                    # Input for model
                    input_data = pd.DataFrame({

                        "revenue_ttm":
                        [revenue]

                    })


                    # Prediction
                    prediction = model.predict(
                        input_data
                    )[0]


                    st.success(
                        "Prediction Completed Successfully!"
                    )


                    st.markdown(
                    f"""
                    <div class="prediction">

                    <h3>
                    Estimated Market Capitalization
                    </h3>

                    <h1>
                    {format_money(prediction)}
                    </h1>

                    <p>
                    Predicted using Linear Regression
                    </p>

                    </div>
                    """,

                    unsafe_allow_html=True
                    )


                    # Comparison chart
                    chart_data = pd.DataFrame({

                        "Value": [

                            revenue,

                            prediction

                        ]

                    },

                    index=[

                        "Revenue TTM",

                        "Predicted Market Cap"

                    ])


                    st.subheader(
                        "📊 Financial Comparison"
                    )


                    st.bar_chart(
                        chart_data
                    )


                except Exception as e:

                    st.error(
                        "Prediction failed."
                    )

                    st.error(e)


            else:

                st.error(
                    "Model is not available."
                )


        else:

            st.markdown(
            """
            <div class="card">

            <div style="
            text-align:center;
            font-size:70px;
            ">

            📊

            </div>

            <h3 style="
            text-align:center;
            ">

            Ready for Prediction

            </h3>

            <p style="
            text-align:center;
            ">

            Enter the Revenue TTM
            and click Predict Market Cap.

            </p>

            </div>
            """,

            unsafe_allow_html=True
            )


# =========================================================
# SCENARIO ANALYSIS
# =========================================================
elif page == "📊 Scenario Analysis":

    st.header(
        "📊 Revenue Scenario Analysis"
    )

    st.write(
        """
        Compare different company revenue values
        and see how the model predicts
        market capitalization.
        """
    )


    revenues = st.text_input(

        "Enter Revenue Values",

        "1000000000, 5000000000, 10000000000"
    )


    if st.button(
        "📊 Analyze Scenarios"
    ):

        if model_loaded:

            try:

                values = [

                    float(x.strip())

                    for x in
                    revenues.split(",")

                    if x.strip()

                ]


                input_data = pd.DataFrame({

                    "revenue_ttm":
                    values

                })


                predictions = model.predict(
                    input_data
                )


                scenario = pd.DataFrame({

                    "Revenue TTM":
                    values,

                    "Predicted Market Cap":
                    predictions

                })


                st.dataframe(

                    scenario,

                    use_container_width=True

                )


                st.subheader(
                    "📈 Scenario Chart"
                )


                st.line_chart(

                    scenario.set_index(
                        "Revenue TTM"
                    )

                )


            except Exception as e:

                st.error(
                    "Please enter valid numbers."
                )

                st.error(e)


# =========================================================
# BATCH PREDICTION
# =========================================================
elif page == "📁 Batch Prediction":

    st.header(
        "📁 Multiple Company Prediction"
    )

    st.write(
        """
        Upload a CSV file containing
        a column named:

        **revenue_ttm**
        """
    )


    uploaded_file = st.file_uploader(

        "Upload Stock CSV",

        type=["csv"]

    )


    if uploaded_file is not None:

        data = pd.read_csv(
            uploaded_file
        )


        st.subheader(
            "📋 Uploaded Data"
        )


        st.dataframe(

            data.head(),

            use_container_width=True

        )


        if "revenue_ttm" in data.columns:

            if model_loaded:

                clean_revenue = pd.to_numeric(

                    data["revenue_ttm"],

                    errors="coerce"

                )


                valid_rows = (
                    clean_revenue.notna()
                )


                prediction_data = pd.DataFrame({

                    "revenue_ttm":

                    clean_revenue[
                        valid_rows
                    ]

                })


                predictions = model.predict(

                    prediction_data

                )


                data.loc[

                    valid_rows,

                    "Predicted Market Cap"

                ] = predictions


                st.subheader(
                    "🤖 Prediction Results"
                )


                st.dataframe(

                    data,

                    use_container_width=True

                )


                csv = data.to_csv(

                    index=False

                ).encode(
                    "utf-8"
                )


                st.download_button(

                    "⬇️ Download Predictions",

                    csv,

                    "stock_predictions.csv",

                    "text/csv",

                    use_container_width=True

                )


        else:

            st.error(
                "CSV must contain revenue_ttm column."
            )


# =========================================================
# ABOUT MODEL
# =========================================================
elif page == "ℹ️ About Model":

    st.header(
        "🤖 About the Machine Learning Model"
    )


    st.markdown(
    """

    ### Algorithm

    **Linear Regression**

    Linear Regression learns the
    relationship between an input
    variable and a numerical target.

    ### Input

    **Revenue TTM**

    TTM means:

    **Trailing Twelve Months**

    It represents the company's revenue
    during the latest 12-month period.

    ### Target

    **Market Capitalization**

    The model estimates the company's
    market value based on the learned
    relationship with revenue.

    ### Machine Learning Process

    **Stock Dataset**

    ↓

    **Data Cleaning**

    ↓

    **Data Visualization**

    ↓

    **Train / Test Split**

    ↓

    **Linear Regression**

    ↓

    **Model Training**

    ↓

    **Prediction**

    ↓

    **R² Evaluation**

    ↓

    **Save Model (.pkl)**

    ↓

    **Streamlit Application**

    """
    )


    if model_loaded:

        st.success(
            "Model loaded successfully."
        )


        st.write(
            "Model Type:",
            type(model).__name__
        )


        if hasattr(
            model,
            "coef_"
        ):

            st.write(
                "Coefficient:",
                model.coef_
            )


        if hasattr(
            model,
            "intercept_"
        ):

            st.write(
                "Intercept:",
                model.intercept_
            )


# =========================================================
# FOOTER
# =========================================================
st.divider()

st.markdown(
"""
<div style="
text-align:center;
color:#94a3b8;
padding:20px;
">

📈 <b>StockVision AI</b>

<br>

Machine Learning Stock Market
Prediction Application

<br><br>

Built with Python • Streamlit •
Pandas • Scikit-Learn

</div>
""",

unsafe_allow_html=True
)