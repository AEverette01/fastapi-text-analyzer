import streamlit as st
import pandas as pd
import plotly.express as px
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

st.title("Sentiment Analysis System")

choice = st.sidebar.selectbox("My Menu", ("HOME", "ANALYSIS", "VISUALIZATION"))

if choice == "HOME":
    st.image('https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTuK0Hz89cm8u2tJLDMfP1w2otn3l1QzN19BA&s')

elif choice == "ANALYSIS":
    url = st.text_input("enter google sheet url")
    cn = st.text_input("enter column name to be analyzed")
    btn = st.button("analyze")
    
    if btn:
        # Note: Ensure the URL is the direct CSV export link for Google Sheets
        df = pd.read_csv(url)
        x = df[cn]
        
        mymodel = SentimentIntensityAnalyzer()
        l = []
        
        for k in x:
            pred = mymodel.polarity_scores(k)
            if pred['compound'] > 0.01:
                l.append("Positive")
            elif pred['compound'] < -0.01:
                l.append("Negative")
            else:
                l.append("Neutral")
        
        df['Sentiment'] = l
        df.to_csv("results.csv", index=False)
        st.write("analysis successful and results are saved as results.csv file")
        print(df)

elif choice == "VISUALIZATION":
    df = pd.read_csv("results.csv")
    choice2 = st.selectbox("choose visualization", ("None", "Table", "Pie Chart", "Histogram"))
    
    if choice2 == "Table":
        st.dataframe(df)
        
    elif choice2 == "Pie Chart":
        posper = (len(df[df['Sentiment'] == "Positive"]) / len(df)) * 100
        negper = (len(df[df['Sentiment'] == "Negative"]) / len(df)) * 100
        neuper = (len(df[df['Sentiment'] == "Neutral"]) / len(df)) * 100
        
        fig = px.pie(values=[posper, negper, neuper], names=["Positive", "Negative", "Neutral"])
        st.plotly_chart(fig)
        
    elif choice2 == "Histogram":
        c = st.selectbox("Choose Column", df.columns)
        fig = px.histogram(x=df[c], color=df['Sentiment'])
        st.plotly_chart(fig)