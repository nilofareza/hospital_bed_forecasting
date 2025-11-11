
import streamlit as st
import plotly.express as px
import pandas as pd

#page configuration
st.set_page_config(
    page_title='Hospital Infrastructure Readiness - India',
    layout='wide', initial_sidebar_state='expanded')
st.title('Hospital Infrastructure Readiness Forecast - India (2025-2030)')
st.markdown("""This dashboard visualizes **hospital bed capacity**, **forecasted demand**,
and **infrastructure gaps** for Indian states based on WHO recommendations
(3 beds per 1000 population).""")

#load data
@st.cache_data
def load_data():
  df = pd.read_csv('/content/Hospital_Bed__Requirement_Forecast_2025_2030.csv')
  df['Year'] = df['Year'].astype(int)
  return df

df = load_data()

#sidebar controls
st.sidebar.header('Filter Options')
state = st.sidebar.selectbox('Select a State/UT', sorted(df['State'].unique()))
year = st.sidebar.slider('Select Year', min_value=2025, max_value=2030, value=2025, step=1)

filtered = df[(df['State'] == state) & (df['Year'] == year)]

#key metrics
st.subheader(f'Key Metrics - {state} ({year})')
col1, col2, col3 = st.columns(3)
col1.metric('Population', f'{int(filtered["Population"].values[0]):,}')
col2.metric('Current Beds', f'{int(filtered["Current Beds"].values[0]):,}')
col3.metric('Beds Needed', f'{int(filtered["Beds Needed"].values[0]):,}')

gap = int(filtered['Bed Gap'].values[0])
st.metric('Gap in Beds', f'{gap:,}', delta = f'{'+' if gap >= 0 else ''}{gap:,}')

#line chart - forecast over time
st.markdown('### Forecast Trend (2025-2030)')
state_df = df[df['State'] == state]
fig = px.line(state_df, x='Year', y='Beds Needed', markers=True,
              title=f'Forecasted Bed Requirements for {state}',
              labels={'Year': 'Year', 'Beds Needed': 'Beds Needed'},)
st.plotly_chart(fig, use_container_width=True)

#bar chart - gap comparison
st.markdown('### Gap Comparison by State (2030)')
under_resourced_states = df[df['Year'] == 2030].sort_values(by='Bed Gap',ascending=False)
fig2 = px.bar(under_resourced_states.head(10), x='Bed Gap', y='State', orientation='h',
              title='Top 10 States with Largest Bed Shortage by 2030', color='Bed Gap',
              labels={'Bed Gap': 'Beds Shortfall', 'State': 'State'},)
st.plotly_chart(fig2, use_container_width=True)

#data download
st.markdown('### Download Data')
csv = df.to_csv(index=False).encode('utf-8')
st.download_button('Download Full Forecast Data (CSV)', data=csv,
                   file_name='Hospital_Bed_Requirement_Forecast_2025_2030.csv', mime='text/csv')
#marking developer name
st.markdown('---')
st.caption('Developed by Nilofa Reza | Healthcare Data & Digital Health Analytics | 2025')

