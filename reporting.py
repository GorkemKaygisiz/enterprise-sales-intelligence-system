def generateReport(analysisResults):
    df = analysisResults['CurrentTable']
    cities = analysisResults['CityPerformance']
    months = analysisResults['MonthlyTrend']
    products = analysisResults['ProductPerformance']


    totalSales  = df['AmountWithVat'].sum()
    mostProfitableCity = cities.index[0]
    bestMonth = months.index[0]

    #Riskli bölge/şehir tespiti
    #Toplam gelire göre sıraladığımız şehirler listesinden son satırı alıyoruz. Bu bize en düşük satış yapılan şehri veriyor.

    worstCity =cities.index[-1]
    worstSales = cities.iloc[-1]

    riskStatus = (worstCity, worstSales <500000)

    if riskStatus[1]==True:
        riskNotification= f'Dikkat! {riskStatus[0]} bölgesindeki satışlar risk altında!'
    else:
        riskNotification= f'Mevcut risk yok.'

    #Yöneticiye rapor çıktısı oluşturuyoruz
    print('YÖNETİCİ ÖZET RAPORU')
    print('-'*20)
    print(f'Toplam Satış:{totalSales:,.2f} TL')
    print(f'En Karlı Şehir: {mostProfitableCity}')
    print(f'En İyi Ay: {bestMonth}')
    print(f'Risk Durumu: {riskNotification}')
