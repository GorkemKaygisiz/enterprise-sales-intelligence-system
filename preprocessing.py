import pandas as pd


def determineCategory(amount):
    if amount >=25000:
        return 'High Value'
    
    elif amount >=10000:
        return 'Medium Value'
    else:
        return 'Low Value'




def cleanData(df):

    try:
        #Amount sütunundaki eksik değerleri ortalama tutar ile doldurma işlemi yapıyoruz.
        meanAmount = df['Amount'].mean()
        df['Amount'].fillna(meanAmount,inplace=True)

        #Outlier silme işlemi yapıyoruz. Tutar 500.000'den büyük değerleri dışarı atıyoruz ve df'i güncelliyoruz.
        df=df[df['Amount']<500000].copy()


        #String normalizasyonu
        #City sütunudaki tüm sehirleri büyük yapıyoruz.
        df['City']=df['City'].str.upper()

        #Yeni sütun üretme, kdvli tutar.
        df['AmountWithVat']=df['Amount'] * 1.18

        #Ek olarak alışveriş kategorisini sütun olarak atıyoruz. Miktara göre belirliyoruz ve bunu apply() ile yapıyoruz.
        df['Category'] =df['Amount'].apply(determineCategory)
        
        return df




    except Exception as e:
        #Olası bir hataya karşı kullanıcıya hata çıktısı veriyoruz
        print(f'Veri temizleme sırasında bir hata oluştu: {e}')
        return None
