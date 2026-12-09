import pandas as pd
from scipy.stats import chi2_contingency
def summarize(df):
    return df.groupby('channel').agg(users=('user_id','size'),activation=('activated','mean'),d7_retention=('retained_d7','mean'))
def experiment(df):
    table=pd.crosstab(df.variant,df.activated)
    return chi2_contingency(table,correction=False).pvalue
if __name__=='__main__':
    df=pd.read_csv('data/users.csv')
    assert df.user_id.is_unique and (df.retained_d7<=df.activated).all()
    print(summarize(df).to_string())
    print('Activation experiment p-value:',experiment(df))
