# House Price Predictor

A Machine Learning project that predicts house prices using Linear Regression.  
The project uses the Bengaluru House Prices dataset and performs data preprocessing, feature extraction, model training, and price prediction.

---

## Features

- Data preprocessing and cleaning
- BHK feature extraction
- Handling missing values
- Converting total square feet values
- Linear Regression model training
- House price prediction
- Model evaluation using Mean Squared Error

---

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-Learn

---

## Dataset

The project uses the Bengaluru House Prices dataset.

---

## Project Structure

```bash
House_Price_predictor/
│
├── main.py
├── house_price.ipynb
├── bengaluru_house_prices.csv
├── Housing.pdf
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/Aadhya73/House_Price_predictor.git
```

Move into the project folder:

```bash
cd House_Price_predictor
```

Install dependencies:

```bash
pip install pandas numpy scikit-learn
```

---

## Run the Project

```bash
python main.py
```

---

## Machine Learning Algorithm Used

- Linear Regression

---

## Features Used for Prediction

- Total Square Feet
- Number of Bathrooms
- Number of BHK

---

## Output

The model predicts house prices based on user input values.

Example:

```python
model.predict([[1500, 2, 3]])
```

---

## Future Improvements

- Add Streamlit Web App
- Improve prediction accuracy
- Add location-based prediction
- Deploy project online

---

## Author

Aadhya Govil
