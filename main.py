import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

# Load dataset
data = pd.read_csv('bengaluru_house_prices.csv')

# Extract BHK from size column
data['bhk'] = data['size'].str.extract('(\d+)')
data['bhk'] = pd.to_numeric(data['bhk'], errors='coerce')

# Convert total_sqft properly
def convert_sqft(x):
    try:
        if '-' in str(x):
            tokens = x.split('-')
            return (float(tokens[0]) + float(tokens[1])) / 2
        return float(x)
    except:
        return None

data['total_sqft'] = data['total_sqft'].apply(convert_sqft)

# Keep universal columns only
data = data[['total_sqft', 'bath', 'bhk', 'price']]

# Drop missing values
data = data.dropna()

# Features and target
X = data[['total_sqft', 'bath', 'bhk']]
y = data['price']

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Predict
predictions = model.predict(X_test)

print("Sample predictions:", predictions[:5])

# Evaluate
mse = mean_squared_error(y_test, predictions)
print("Mean Squared Error:", mse)

# Test custom input
print("Predicted price:", model.predict([[1500, 2, 3]]))