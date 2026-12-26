# AI-Powered-Bank-Customer-Churn-Prediction-System
# AI-Powered Bank Customer Churn Prediction System

An end-to-end banking churn analysis and interactive prediction project built around `Churn_Modelling.csv` (10,000 customer records, 0 missing values, 0 duplicates), exploratory data analysis scripts/notebooks, and a Streamlit scoring interface.

## Key Dataset & EDA Findings
- **Dataset size:** 10,000 rows × 14 columns (`RowNumber`, `CustomerId`, `Surname`, `CreditScore`, `Geography`, `Gender`, `Age`, `Tenure`, `Balance`, `NumOfProducts`, `HasCrCard`, `IsActiveMember`, `EstimatedSalary`, `Exited`).
- **Overall churn rate:** 20.37% (2,037 exited vs. 7,963 stayed).
- **Geography churn:** Germany (32.44%) is roughly double France (16.15%) and Spain (16.67%).
- **Gender churn:** Female (25.07%) vs. Male (16.46%).
- **Activity status:** Inactive members (26.85%) vs. active members (14.27%).
- **Product count:** Churn varies sharply by `NumOfProducts` (1: 27.71%, 2: 7.58%, 3: 82.71%, 4: 100.00%).
- **Numeric correlations with `Exited`:** `Age` (0.285), `Balance` (0.119), `IsActiveMember` (-0.156), `NumOfProducts` (-0.048), `CreditScore` (-0.027).

## Project Structure
- `app.py` — Streamlit web app (`AI Bank Customer Churn Prediction`) that loads `models/best_churn_model.pkl` and `models/preprocessor.pkl`, collects customer inputs, and displays churn probability, `Exited`/`Stayed` prediction, and `High`/`Medium`/`Low` risk level.
- `churn.py` — Initial data loading, shape/info checks, missing-value summary, and EDA starter code.
- `requirements.txt` — Python dependencies (`pandas`, `numpy`, `matplotlib`, `seaborn`, `openpyxl`, `scikit-learn`, `xgboost`, `jupyter`, `streamlit`).
- `Churn_Modelling.csv` / notebooks — EDA, distributions, boxplots, churn breakdowns, and correlation matrix (update local OneDrive paths to relative repo paths before sharing).
- 
