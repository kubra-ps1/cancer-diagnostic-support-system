import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import joblib

names=["Sample code number","Clump Thickness","Uniformity of Cell Size","Uniformity of Cell Shape","Marginal Adhesion","Single Epithelial Cell Size","Bare Nuclei","Bland Chromatin","Normal Nucleoli","Mitoses","Class"]
path=r".\breast-cancer-wisconsin.data"
df=pd.read_csv(path,header=None,names=names)
data=df.copy()
data.drop("Sample code number",axis=1,inplace=True)
# 4 değerini 1'e, 2 değerini 0'a dönüştür
data['Class'] = data['Class'].map({4: 1, 2: 0})

data["Bare Nuclei"]=data["Bare Nuclei"].replace("?",np.nan)
data['Bare Nuclei'] = pd.to_numeric(data['Bare Nuclei'])
data["Bare Nuclei"]=data.groupby("Class")["Bare Nuclei"].transform(lambda x:x.fillna(x.mode()[0]))


X=data.drop("Class",axis=1)
y=data["Class"]
x_train,x_test,y_train,y_test=train_test_split(X,y,train_size=0.8,random_state=42)
scaler=StandardScaler()
x_train_scaled=scaler.fit_transform(x_train)
x_test_scaled=scaler.transform(x_test)

model=LogisticRegression(random_state=42)
model.fit(x_train_scaled,y_train)
y_pred=model.predict(x_test_scaled)
accuracy=accuracy_score(y_test,y_pred)
print(f"modelin doğruluk  oranı {accuracy:.4f}")

joblib.dump(model,"breast_cancer_model.joblib")
joblib.dump(scaler,"scaler.joblib")
print("model ve ölçekleyici başarıyla kaydedildi")
