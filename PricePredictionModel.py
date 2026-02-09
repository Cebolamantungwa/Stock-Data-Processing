import pandas as panda 
from scipy.sparse import spmatrix
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
#from sklearn.metrics import mean_squared_error
import  math, datetime
import numpy as np
from datetime import datetime, timedelta
import matplotlib.pyplot as plt 
import matplotlib.style as  style  

style.use('ggplot')

file_path ="C:/Users/deshin123/OneDrive/Documents/Data Projects/DataProcessor/Silver/Stock.csv"

df = panda.read_csv(file_path)

df['HL_PCT'] = (df['high']-df['close'])/df['close'] * 100
df['PCT_change'] = (df['close']-df['open'])/df['open'] * 100
df = df[['timestamp','close','HL_PCT','PCT_change','volume']]

forecast_col  = 'close'
df.fillna(-999999,inplace = True)

forecast_out = int(math.ceil(0.01*len(df)))


df['label'] = df[forecast_col].shift(-forecast_out)


X = np.array(df[['close','HL_PCT','PCT_change','volume']])
scaler=StandardScaler()
X = scaler.fit_transform(X)

X_lately = X[-forecast_out:]
X = X[:-forecast_out]


df.dropna(inplace = True)
Y = np.array(df['label']) 

x_train,x_test,y_train,y_test=train_test_split(X,Y,test_size=0.2,random_state=0)


model = LinearRegression(n_jobs=-1)
model.fit(x_train,y_train)
accuracy = model.score(x_test,y_test)

forecast_set = model.predict(X_lately)


df['forecast'] = np.nan

df['timestamp'] = panda.to_datetime(df['timestamp'])
df.set_index('timestamp', inplace=True)

last_date = df.index[-1]
next_date = last_date

for forecast in forecast_set:
    next_date += timedelta(days=1)
    df.loc[next_date, 'forecast'] = forecast

    
df['close'].plot(label='Actual Price')
df['forecast'].plot(label='Forecast')
plt.legend(loc=4)
plt.xlabel('Date')
plt.ylabel('Price')
plt.show()
print('Executed Successfully')