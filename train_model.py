import pandas as pd
from sklearn.linear_model import LogisticRegression
import joblib

data={
    'amount':[100,2000,300,5000,7000,150,2500],
    'time':[1,2,1,3,5,2,3],
    'fraud': [0,1,0,1,1,0,1]
}

df= pd.DataFrame(data)

X=df[['amount', 'time']]
y=df['fraud']

model=LogisticRegression()
model.fit(X,y)

joblib.dump(model, 'fraud_model.pkl')

print('Model trained and saved successfully!')