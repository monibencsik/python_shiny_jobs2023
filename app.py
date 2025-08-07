import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from shiny.express import input, render, ui
from functools import partial
from shiny.ui import page_navbar

ui.page_opts(
    title="Analysis of job postings dataset from LinkedIn 2023",
    page_fn=partial(page_navbar, id="page"),
)
#Data import
datajobs = pd.read_csv("/Users/mbencsik/Documents/python/linkedin2023_shiny/datajobs.csv")
month_order = ["January", "February", "March", "April", "May", "June", 
               "July", "August", "September", "October", "November", "December"]

# Nav panel 1
with ui.nav_panel("Work Type Analysis"):
    ui.h3("Job Postings by Work Type")
    ui.markdown("""
    #### About This Analysis
    
    The aim of this project is to visualize some of the features from the job postings dataset, 
    and to make it interactive with Shiny. The dataset has been processed entirely with pandas.
    
    #### Results
    
    We can conclude that most jobs in the data domain are advertised as full-time positions. 
    The majority of advertisements go live in August and November. There does not seem to be 
    a difference in the salary based on the month it was advertised.
    """)
    
    ui.hr()
    #Plots
    @render.plot(width=400, height=400)
    def datajob_hist():
        plt.figure(figsize=(6, 6))
        ax = sns.histplot(data=datajobs, x="formatted_work_type")
        ax.set_title("All Data Jobs Work Type Distribution")
        ax.tick_params(axis='x', labelrotation=45)
        plt.tight_layout()
    
    ui.hr()
    
    ui.h3("Salary Analysis by Work Type")
    
    ui.input_radio_buttons(
        id='work_type_species',
        label='Work Types',
        choices=["Full-time", "Contract", "Part-time", "Internship", "Temporary", "Other"]
    )
    
    @render.plot(width=400, height=400)
    def data_worktype_plot():
        worktype = input.work_type_species()
        sel = datajobs.loc[datajobs["formatted_work_type"] == worktype]
        
        plt.figure(figsize=(6, 6))
        if len(sel) > 0:
            plot_data = sel.head(20) if len(sel) > 20 else sel
            plot_data = plot_data.copy()
            plot_data["listed_month"] = pd.Categorical(plot_data["listed_month"], categories=month_order, ordered=True)
            plot_data = plot_data.sort_values("listed_month")
            
            ax = sns.scatterplot(data=plot_data, x="listed_month", y="max_salary")
            ax.set_title(f"{worktype} Data Jobs - Max Salary by Month")
            ax.tick_params(axis='x', labelrotation=45)
        else:
            plt.text(0.5, 0.5, f'No data available for {worktype}', 
                    horizontalalignment='center', verticalalignment='center',
                    transform=plt.gca().transAxes, fontsize=12)
            plt.title(f"{worktype} - No Data Available")
        plt.tight_layout()

# Nav panel 2 
with ui.nav_panel("Remote Work Analysis"):
    ui.h3("Remote Work Salary Analysis")
    ui.markdown("""
    #### Remote Work Trends
    
    This section analyzes the relationship between remote work options and salary levels.
    You can filter the data to see patterns for remote vs non-remote positions.
    
    #### Data Notes
    
    The dataset includes information about whether positions allow remote work,
    which helps understand current market trends in flexible work arrangements.
    """)
    
    ui.hr()
    #Plot
    ui.input_radio_buttons(
        id='remote_work',
        label='Remote?',
        choices=["Yes, remote", "Not remote"]
    )
    
    @render.plot(width=400, height=400)
    def data_remote_plot():
        remote = input.remote_work()
        sel = datajobs.loc[datajobs["remote_allowed"] == remote]
        
        plt.figure(figsize=(6, 6))
        if len(sel) > 0:
            plot_data = sel.head(50) if len(sel) > 50 else sel
            month_counts = plot_data.groupby("listed_month")["max_salary"].mean().reindex(month_order).dropna()
            
            ax = sns.barplot(x=month_counts.index, y=month_counts.values)
            ax.set_title(f"{remote} - Data Jobs Avg Max Salary by Month")
            ax.set_xlabel("Month")
            ax.set_ylabel("Average Max Salary")
            ax.tick_params(axis='x', labelrotation=45)
        else:
            plt.text(0.5, 0.5, f'No data available for {remote}', 
                    horizontalalignment='center', verticalalignment='center',
                    transform=plt.gca().transAxes, fontsize=12)
            plt.title(f"{remote} - No Data Available")
        plt.tight_layout()