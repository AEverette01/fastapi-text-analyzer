import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

"""
df=pd.read_csv("https://docs.google.com/spreadsheets/d/1IiLMXtlfNSmDVmEOYcuUdbTsnaKodddBtHA8DC9WY_o/export?format=csv&usp=sharing")
x=df['Opinion']
for k in x:
    print(k)
"""
# Initialize the VADER sentiment analyzer
mymodel = SentimentIntensityAnalyzer()

# Analyze a sample sentence
pred = mymodel.polarity_scores("I Hate Dominoes Pizza")

# Output the sentiment based on the compound score
if (pred['compound'] > 0.01):
    print("Sentiment is Positive")
elif (pred['compound'] < -0.01):
    print("Sentiment is Negative")
else:
    print("Sentiment is Neutral")










































import pandas as pd
df=pd.read_csv("https://docs.google.com/spreadsheets/d/1IiLMXtlfNSmDVmEOYcuUdbTsnaKodddBtHA8DC9WY_o/export?format=csv&usp=sharing")
x=df['Opinion']
for k 
