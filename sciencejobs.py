import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import datetime as dt

#Load the full dataset
df = pd.read_csv("/Users/mbencsik/Documents/sql/job_postings/job_postings.csv")

#Set keywords
keywords = "protein|spectrom"

#Filter and transform dataframe
filtered_df = df[df['title'].str.contains(keywords, case=False, na=False, regex=True)]
short_df = filtered_df[["title", "max_salary", "pay_period", "formatted_work_type", "original_listed_time", "remote_allowed"]]
short_df["listed_time"] = pd.to_datetime(short_df["original_listed_time"]/1000, unit='s') 
short_df_sorted = short_df.sort_values(by='max_salary', ascending=False)
sciencejobs = short_df_sorted.drop(columns= "original_listed_time", axis = 1)

#Save new smaller dataset
#sciencejobs.to_csv("sciencejobs.csv")
print(sciencejobs["formatted_work_type"].unique())