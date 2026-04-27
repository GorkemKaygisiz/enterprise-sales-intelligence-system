import pandas as pd
import numpy as np


cityList=['Istanbul','Ankara','Eskisehir','Adana','Mersin','Mugla','Izmir','Kayseri','Bursa','Samsun','Edirne','Tekirdag','Balikesir','Afyonkarahisar','Çanakkale']
productList =['Laptop','Phone','Monitor','Tablet','Headphones','Keyboard','Mouse','Television']
monthList = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']

def generateSalesData(row_count=1000):

    customerID = np.random.randint(1000,5000,size=row_count)
    city = np.random.choice(cityList,size=row_count)
    product =np.random.choice(productList,size=row_count)
    month = np.random.choice(monthList,size=row_count)
    amount = np.random.randint(1000,50000,size=row_count)

    #Verilerimizi DataFrame'e kolayca çevirmek için geçici bir Dictionary olarak tutuyoruz.
    dataDict={'CustomerId': customerID,
        'City': city,
        'Product': product,
        'Month': month,
        'Amount': amount}
    df=pd.DataFrame(dataDict)

    #İlk 20 satırın tutarını NaN yapıyoruz
    df.loc[0:20,'Amount'] =np.nan



    #Bazı değerleri outlier yapıyoruz.
    df.loc[150, 'Amount'] = 5000000.0
    df.loc[850, 'Amount'] = 9000000.0

    return df

