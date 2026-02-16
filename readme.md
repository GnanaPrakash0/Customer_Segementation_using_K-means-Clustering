# Customer Segmentation Using K-Means Clustering

This project applies the K-Means clustering algorithm to segment customers based on their **Annual Income** and **Spending Score**.  
It is based on exploratory data analysis and unsupervised machine learning techniques to discover meaningful customer groups.

---

## Project Objective

To group customers into different clusters so that businesses can better understand purchasing behavior and target customers more effectively.

---

## Project Structure
Customer-Segmentation/
│
├── data/
│ └── raw/
│ └── Mall_Customers.csv
│
├── src/
│ ├── data_preprocessing.py
│ ├── eda.py
│ ├── model_training.py
│ └── visualization.py
│
├── run_pipeline.py
├── requirements.txt
├── README.md
└── .gitignore

---

## Technologies Used

- Python  
- Pandas  
- NumPy  
- Matplotlib  
- Seaborn  
- Scikit-learn  

---

## How to Run the Project

### 1. Clone Repository
### 2. Install Dependencies
### 3. Run Pipeline

---

## Workflow

1. Load dataset  
2. Check missing values  
3. Select important features  
4. Use Elbow Method to determine optimal clusters  
5. Train K-Means model  
6. Visualize customer clusters  

---

## Dataset

Mall Customers Dataset contains the following columns:

- CustomerID  
- Gender  
- Age  
- Annual Income (k$)  
- Spending Score (1-100)

---

## Output

- Elbow Method graph  
- Scatter plot showing customer segments  

---

## Future Enhancements

- Save trained model  
- Add scaling and normalization  
- Try different clustering algorithms  
- Build a web app using Streamlit  

---

## Author

Gnana Prakash
