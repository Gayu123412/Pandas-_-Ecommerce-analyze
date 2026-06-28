import pandas as pd

Data = pd.read_csv('Ecommerce Purchases')
print(Data)

'Retrive first 10 rows?'
print(Data.head(10))

print(Data.tail(10))

'Check datatype of each column?'
print(Data.dtypes)
'Check NULL values in the dataset'
print(Data.isnull().sum())
'How many rows and columns are there in the dataset?'
print(len(Data.columns))
print(len(Data))
print(Data.info())

'High and Lowest puchases prices?'
print(Data.columns)
print(Data['Purchase Price'].max())
print(Data['Purchase Price'].min())

'average Purchase price?'
print(Data['Purchase Price'].mean())
'How many people have french 'fr' as their language? Language'
print(Data.columns)
print(Data[Data['Language'] == 'fr'])
print(len(Data[Data['Language'] == 'fr']))
print(Data[Data['Language'] == 'fr'].count())

'WHich contains engineers?'
print(Data.columns)
print(len(Data[Data['Job'].str.contains('engineer',case=False)]))

'Find email of a person wihth the following IP address 132.207.160.22?'
'i want to know Job column also'
print(Data.columns)
print(Data[Data['IP Address'] == '132.207.160.22']['Email'])  
print(len(Data[Data['IP Address'] == '132.207.160.22']))

'How many people have mastercard as their credit card provider  and make a purchase aove 50?'
print(Data.columns)
mask = (Data['CC Provider'] == 'Mastercard') & (Data['Purchase Price'] > 50)
print(len(Data[mask]))   

'find email of the person with the following credit card number: 4664825258997302'   

print(Data[Data['Credit Card'] == 4664825258997302]['Email'])

locss  = Data.loc[Data['Credit Card'] == 4664825258997302,'Email']
print(locss)

ilocss  = Data.loc[Data['Credit Card'] == 4664825258997302,'Email'].iloc[0]
print(ilocss)

'How many people purchase during AM and during PM?'
'used to count the frequency of unique values in a Series or a DataFrame column.'
print(Data['AM or PM'].value_counts())

'How many people have credit card that expires in 2020?'
print(Data['CC Exp Date'])
def yearfind():
    count = 0
    for i in Data['CC Exp Date']:
        if i.split('/')[1] == '20':
            count += 1
    return count
print(yearfind())

years = Data['CC Exp Date'].apply(lambda x:x[:2] == '05')
print(len(Data[years]))

'Top 5 most popular email providers'

print(Data['Email'])
            
List1=[]

for i in Data['Email']:
    List1.append(i.split("@")[1])
Data['ABC']=List1
print(Data.head(1))
print(Data['ABC'].value_counts())
print(Data['ABC'].value_counts().head())
'using lambda'

gmail_count = Data['Email'].apply(lambda x:x.split('@')[1])
print(gmail_count.value_counts().head())

print(Data.columns)
print(Data['ABC'])