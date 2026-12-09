import os
import pandas as pd
import streamlit as st
from analyze import summarize, experiment
st.set_page_config(page_title='Product Pulse',layout='wide')
st.title('Product Pulse | Retention review')
st.caption('Synthetic portfolio data • fully observed D7 cohorts')
df=pd.read_csv('data/users.csv')
channels=st.multiselect('Channel',sorted(df.channel.unique()),default=sorted(df.channel.unique()))
view=df[df.channel.isin(channels)]
if view.empty:
    st.stop()
a,b,c=st.columns(3)
a.metric('Signups',len(view))
b.metric('Activation',f'{view.activated.mean():.1%}')
c.metric('D7 retention',f'{view.retained_d7.mean():.1%}')
summary=summarize(view)
st.bar_chart(summary[['activation','d7_retention']])
st.dataframe(summary)
view=view.assign(cohort=pd.to_datetime(view.signup_date).dt.to_period('M').astype(str))
st.line_chart(view.groupby('cohort').retained_d7.mean())
st.write('Full experiment p-value',experiment(df))
if st.button('Generate AI executive summary'):
    if not os.getenv('GEMINI_API_KEY'):
        st.warning('Set GEMINI_API_KEY to enable optional AI.')
    else:
        from google import genai
        client=genai.Client(api_key=os.environ['GEMINI_API_KEY'])
        result=client.models.generate_content(model=os.getenv('GEMINI_MODEL','gemini-2.5-flash'),contents='Summarize these synthetic aggregate metrics. Distinguish observations from hypotheses; do not invent numbers. '+summary.to_csv())
        st.write(result.text)
