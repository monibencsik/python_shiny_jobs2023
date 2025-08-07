import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import datetime as dt

#Load the full dataset
df = pd.read_csv("/Users/mbencsik/Documents/sql/job_postings/job_postings.csv")

#Set keywords
keywords = "data|engineer|analyst"

#Filter and transform dataframe
filtered_df = df[df['title'].str.contains(keywords, case=False, na=False, regex=True)]
short_df = filtered_df[["title", "max_salary", "pay_period", "formatted_work_type", "original_listed_time", "remote_allowed"]]
short_df["listed_time"] = pd.to_datetime(short_df["original_listed_time"]/1000, unit='s')
short_df["listed_month"] = short_df["listed_time"].dt.month_name()
short_df_sorted = short_df.sort_values(by='max_salary', ascending=False)
datajobs = short_df_sorted.drop(columns= "original_listed_time", axis = 1)

datajobs["remote_allowed"] = datajobs["remote_allowed"].fillna(0)
datajobs["remote_allowed"] = datajobs["remote_allowed"].replace({
    0.0: "Not remote",
    1.0: "Yes, remote"
})

#Save new smaller dataset
datajobs.to_csv("/Users/mbencsik/Documents/python/linkedin2023_shiny/datajobs.csv")
#ax = sns.histplot(data = datajobs, x = "remote_allowed")
#ax.set_title("Remote allowed? ")
#plt.show()

#print(datajobs["remote_allowed"])
#print(datajobs.info())
#remote_data = datajobs[datajobs["remote_allowed"] == "0.0"]
#ax = sns.scatterplot(data = remote_data[:10], x = "listed_time", y = "max_salary")
#ax.set_title("Remote allowed? ")
#plt.show()
#print(remote_data[["max_salary", "listed_time", "remote_allowed"]])
#print(remote_data.info())
#print(datajobs['remote_allowed'].unique())
#print(short_df.info())


