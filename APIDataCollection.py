import requests

# fetching data online

url = 'https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol=IBM&apikey=R4FS23WS2I0RRKHH&datatype=csv'
response = requests.get(url)


if response.status_code == 200:
    
    with open('C:/Users/deshin123/OneDrive/Documents/Data Projects/DataProcessor/Bronze/Stock.csv','w') as f:
        f.write(response.text)
        print("completed")
else:
    print("failed to retrieve the data")        


