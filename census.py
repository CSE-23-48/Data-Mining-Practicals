import pandas as pd
from sklearn.preprocessing import LabelEncoder

cols = ['age','workclass','fnlwgt','education','education_num',
        'marital_status','occupation','relationship','race',
        'sex','capital_gain','capital_loss','hours_per_week',
        'native_country','income']

df = pd.read_csv("adult.data", names=cols, skipinitialspace=True)


df.replace('?', pd.NA, inplace=True)
df.dropna(inplace=True)


df['edu_info'] = df['education'] + "_" + df['education_num'].astype(str)


df.drop('fnlwgt', axis=1, inplace=True)

le = LabelEncoder()
for col in df.select_dtypes(include='object').columns:
    df[col] = le.fit_transform(df[col])


df['age_group'] = pd.cut(df['age'],
                         bins=[0,25,45,65,100],
                         labels=['Young','Adult','Middle','Senior'])

df.to_csv("output.csv", index=False)

print("Completed Successfully")