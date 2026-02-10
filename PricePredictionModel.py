import pandas as pd
import numpy as np
import math
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

# Load data
file_path = "C:/Users/deshin123/OneDrive/Documents/Data Projects/DataProcessor/Silver/Stock.csv"
df = pd.read_csv(file_path)


# Feature engineering
df['HL_PCT'] = (df['high'] - df['close']) / df['close'] * 100
df['PCT_change'] = (df['close'] - df['open']) / df['open'] * 100

df['timestamp'] = pd.to_datetime(df['timestamp'])
df.set_index('timestamp', inplace=True)

df = df[['close', 'HL_PCT', 'PCT_change', 'volume']]


# Forecast horizon (1% of dataset)
forecast_out = int(math.ceil(0.01 * len(df)))

# Create label
df['label'] = df['close'].shift(-forecast_out)
df.dropna(inplace=True)

# Features & labels
X = df[['close', 'HL_PCT', 'PCT_change', 'volume']].values
y = df['label'].values

# Time-based split (NO SHUFFLE)
split_index = int(len(X) * 0.8)
X_train, X_test = X[:split_index], X[split_index:]
y_train, y_test = y[:split_index], y[split_index:]

# Scaling (NO LEAKAGE)
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)
df.sort_index(inplace=True)

accuracy = model.score(X_test, y_test) 
print(f"Model R² Score: {accuracy:.4f}")

# Forecast future prices
X_lately = scaler.transform(X[-forecast_out:])
forecast_set = model.predict(X_lately)

# Create future dates (business days only)
last_date = df.index.max()

future_dates = pd.bdate_range(
    start=last_date + pd.Timedelta(days=1),
    periods=forecast_out
)

forecast_df = pd.DataFrame(
    data=forecast_set,
    index=future_dates,
    columns=['forecast']
)

# Plot
plt.figure(figsize=(12,6))
plt.plot(df.index, df['close'], label='Actual Price')
plt.plot(forecast_df.index, forecast_df['forecast'], label='Forecast', linestyle='--')
plt.legend()
plt.show()

print("Executed Successfully")
