# Credit Card Fraud Detection Using Machine Learning

## 1. Project Details

- **Intern ID:** CT-6925
- **Full Name:** PRIYA DHARSINI R
- **Number of Weeks:** 1 MONTH
- **Project Name:** Credit Card Fraud Detection Using Machine Learning

## 2. Project Overview

Credit card fraud is a major problem in digital banking and online transactions.

This project uses Machine Learning to identify potentially fraudulent credit card transactions. The system analyzes transaction data and predicts whether a transaction is normal or fraudulent.

A Logistic Regression algorithm is used to train the model. A Streamlit dashboard allows users to upload a CSV file and view the prediction results.

## 3. Project Objectives

- Analyze credit card transaction data.
- Clean and preprocess the dataset.
- Visualize normal and fraudulent transactions.
- Build a Machine Learning model.
- Predict potentially fraudulent transactions.
- Develop a simple interactive dashboard.

## 4. Technologies Used

- **Programming Language:** Python
- **IDE:** Visual Studio Code
- **Libraries:** Pandas, NumPy, Matplotlib, Seaborn
- **Machine Learning:** Scikit-learn
- **Algorithm:** Logistic Regression
- **Dashboard:** Streamlit
- **Model Storage:** Joblib

## 5. Dataset

The project uses the Credit Card Fraud Detection dataset from Kaggle.

Dataset link:
https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud

Dataset details:
- Original records: 284,807
- Total columns: 31
- Normal transactions: 284,315
- Fraudulent transactions: 492
- Duplicate records removed: 1,081
- Records after cleaning: 283,726

The dataset contains transaction details, including Time, Amount, anonymized features (V1–V28), and Class.

The Class column represents:
- 0 – Normal transaction
- 1 – Fraudulent transaction

## 6. Project Methodology

### Step 1: Data Collection
Downloaded the credit card transaction dataset from Kaggle.

### Step 2: Data Cleaning
- Checked for missing values.
- Identified duplicate records.
- Removed duplicate records.
- Saved the cleaned dataset.

### Step 3: Data Visualization
Created three visualizations:
- Normal vs Fraud Transactions.
- Transaction Amount Distribution.
- Correlation Heatmap.

### Step 4: Model Training
Used Logistic Regression to classify transactions.

The dataset was divided into training and testing sets using an 80:20 split.

StandardScaler was used for feature scaling, and class_weight="balanced" was used to account for the imbalanced dataset.

### Step 5: Model Evaluation
Evaluated the model using:
- Confusion Matrix
- Accuracy
- Precision
- Recall
- F1-score

### Step 6: Dashboard Development
Developed a Streamlit dashboard that allows users to:
- Upload a transaction CSV file.
- View transaction predictions.
- See normal and potentially fraudulent transaction counts.
- View the predicted fraud percentage.
- Download prediction results.

## 7. Model Performance

The Logistic Regression model produced the following test results:

| Metric | Result |
|---|---:|
| Accuracy | 98% |
| Fraud Precision | 6% |
| Fraud Recall | 87% |
| Fraud F1-score | 0.11 |

The model detected 83 out of 95 fraudulent transactions in the test dataset.

**Note:** Although the model achieved 98% accuracy, its fraud precision was low. This means many transactions predicted as fraudulent were actually normal. Further model improvement is required.

## 8. Dashboard Prediction Results

When the cleaned dataset was uploaded to the dashboard, the model produced:

| Prediction | Count |
|---|---:|
| Normal Transactions | 276,565 |
| Fraudulent Predictions | 7,161 |
| Total Transactions | 283,726 |

Predicted fraud percentage: **2.52%**

These are model predictions, not confirmed fraud labels.

## 9. Project Folder Structure

```text
Credit Card Fraud Detection/
│
├── dashboard/
│   └── app.py
│
├── dataset/
│   ├── creditcard.csv
│   └── cleaned_creditcard.csv
│
├── documentation/
│
├── graphs/
│   ├── transaction_count.png
│   ├── transaction_amount.png
│   └── correlation_heatmap.png
│
├── models/
│   ├── fraud_model.pkl
│   └── scaler.pkl
│
├── screenshots/
│
├── src/
│   ├── visualization.py
│   └── model.py
│
├── main.py
└── README.md
```

## 10. How to Run the Project

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_LINK
```

### Step 2: Open the Project Folder

```bash
cd "Credit Card Fraud Detection"
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 5: Install Required Libraries

```bash
pip install pandas numpy matplotlib seaborn scikit-learn joblib streamlit
```

### Step 6: Run the Dashboard

```bash
streamlit run dashboard/app.py
```

Upload a CSV file containing the required transaction features to view predictions.

**Dataset requirement:** Download the original dataset from Kaggle and place it inside the `dataset` folder as `creditcard.csv`. Run the cleaning script before training if the cleaned dataset is not available.

## 11. Future Enhancements

- Improve fraud detection precision.
- Compare multiple Machine Learning algorithms.
- Add more evaluation visualizations.
- Improve dashboard design.
- Explore real-time fraud detection.

## 12. Conclusion

This project demonstrates how Machine Learning can be used to identify potentially fraudulent credit card transactions.

The project includes data collection, data cleaning, visualization, model training, evaluation, and dashboard development.

It provides practical experience in Python programming, data analysis, Machine Learning, and application development.

---

**Project:** Credit Card Fraud Detection Using Machine Learning  
**Developed using:** Python and Machine Learning