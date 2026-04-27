import pandas as pd
import numpy as np

def runAnalytics(df):

    #Numpy ile sayısal veriler üzerinde işlemler.

    salesVector= df['AmountWithVat'].values
    #AmountWithVat sütunundaki değerleri .values ili numpy array'a çeviriyoruz
    
    minSales = np.min(salesVector)
    maxSales = np.max(salesVector)

    #Min-Max normalizasyonu yapıyoruz
    normalizedMatrix = (salesVector - minSales) / (maxSales - minSales)
    df['PerformanceScore'] = normalizedMatrix * 100





    #Temizlenmiş veri üzerinden gruplandırma.
    cityPerformance = df.groupby('City')['AmountWithVat'].agg('sum').sort_values(ascending=False)
    productPerformance = df.groupby('Product')['AmountWithVat'].agg('sum').sort_values(ascending=False)
    monthlyTrend = df.groupby('Month')['AmountWithVat'].agg('mean').sort_values(ascending=False)

    #Tüm sonuçları temiz bir çıktı için paketliyoruz
    analysisResults = {'CurrentTable':df,
                       'CityPerformance':cityPerformance,
                       'ProductPerformance':productPerformance,
                       'MonthlyTrend':monthlyTrend
                       }
    return analysisResults
