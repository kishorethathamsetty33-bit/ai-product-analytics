from pathlib import Path
import random
import pandas as pd
from datetime import date, timedelta
def generate(n=5000):
    rng = random.Random(42)
    rows=[]
    for i in range(n):
        channel=rng.choice(['Organic','Paid','Referral'])
        variant=rng.choice(['A','B'])
        signup=date(2025,1,1)+timedelta(days=rng.randrange(180))
        activated=rng.random()<(.52+(.08 if variant=='B' else 0)+(.08 if channel=='Referral' else 0))
        retained=activated and rng.random()<(.45+(.10 if channel=='Referral' else 0))
        rows.append((i+1,signup.isoformat(),channel,variant,int(activated),int(retained)))
    return pd.DataFrame(rows,columns=['user_id','signup_date','channel','variant','activated','retained_d7'])
if __name__=='__main__':
    Path('data').mkdir(exist_ok=True)
    generate().to_csv('data/users.csv',index=False)
