# -*- coding: utf-8 -*-
"""
Created on Fri Dec 26 22:13:20 2025

@author: savin
"""

import pandas as pd
import numpy as np

data = pd.read_csv("C:/Users/savin/OneDrive/Desktop/spreadsheets for spyder/WA_Fn-UseC_-Telco-Customer-Churn.csv")



data = data.fillna(-999)
data.isnull().sum()

#Base_Code 

percentile_cuts = [10,20,30,40,50,60,70,80,90]
#percentile_cut_output
tenure_per_cut = []

# iterating using loop
for i in percentile_cuts:
    p1 = np.nanpercentile(data['tenure'],i)
    tenure_per_cut.append(p1)
#if values coming as nan, use np.nanpercentile instead of np.percentile

#we want to see if there is a relationship between the feature variable and conversion (target)
#we want to see if "higher the income (feature), higher the conversion rate (target)" is true or not
#this corresponds to writing "if-else" statements in excel

#variable_band
tenure_bands =[]
for i in data['tenure']:
    if i == -999:
        yy = "00_missing value"
    elif i <= tenure_per_cut[0]:
        yy= f"0_less than eq {tenure_per_cut[0]}"
    elif i > tenure_per_cut[0] and i <= tenure_per_cut[1]:
        yy= f"1_{tenure_per_cut[0]} _less than eq {tenure_per_cut[1]}"
    elif i > tenure_per_cut[1] and i <= tenure_per_cut[2]:
        yy= f"2_{tenure_per_cut[1]} _less than eq {tenure_per_cut[2]}"
    elif i > tenure_per_cut[2] and i <= tenure_per_cut[3]:
        yy= f"3_{tenure_per_cut[2]} _less than eq {tenure_per_cut[3]}"
    elif i > tenure_per_cut[3] and i <= tenure_per_cut[4]:
        yy= f"4_{tenure_per_cut[3]} _less than eq {tenure_per_cut[4]}"
    elif i > tenure_per_cut[4] and i <= tenure_per_cut[5]:
        yy= f"5_{tenure_per_cut[4]} _less than eq {tenure_per_cut[5]}"
    elif i > tenure_per_cut[5] and i <= tenure_per_cut[6]:
        yy= f"6_{tenure_per_cut[5]} _less than eq {tenure_per_cut[6]}"
    elif i > tenure_per_cut[6] and i <= tenure_per_cut[7]:
        yy= f"7_{tenure_per_cut[6]} _less than eq {tenure_per_cut[7]}"
    elif i > tenure_per_cut[7] and i <= tenure_per_cut[8]:
        yy= f"8_{tenure_per_cut[7]} _less than eq {tenure_per_cut[8]}"
    elif i > tenure_per_cut[8]:
        yy=f"9_grtr than eq {tenure_per_cut[8]}"
    tenure_bands.append(yy)

#creating a new column in the df so we can do a groupBy on it    
data['tenure_bands'] = pd.Series(tenure_bands)

#trying to calculate count and event rate for each band
pop = data.groupby('tenure_bands')['customerID'].count()
rate = data.groupby('tenure_bands')['Churn'].mean()

pop.to_csv("C:/Users/savin/OneDrive/Desktop/Spyder projects/for bivariate churn project/tenure_pop_cnt.csv")
rate.to_csv("C:/Users/savin/OneDrive/Desktop/Spyder projects/for bivariate churn project/tenure_rate.csv")

#end of base code

def bivariate(var):
    
    percentile_cuts = [10,20,30,40,50,60,70,80,90]
    #percentile_cut_output
    tenure_per_cut = []

    # iterating using loop
    for i in percentile_cuts:
        p1 = np.nanpercentile(data[var],i)
        tenure_per_cut.append(p1)
    #if values coming as nan, use np.nanpercentile instead of np.percentile

    #we want to see if there is a relationship between the feature variable and conversion (target)
    #we want to see if "higher the income (feature), higher the conversion rate (target)" is true or not
    #this corresponds to writing "if-else" statements in excel

    #variable_band
    tenure_bands =[]
    for i in data[var]:
        
        if i == -999:
            yy = "00_missing value"            
        elif i <= tenure_per_cut[0]:
            yy= f"0_less than eq {tenure_per_cut[0]}"
        elif i > tenure_per_cut[0] and i <= tenure_per_cut[1]:
            yy= f"1_{tenure_per_cut[0]} _less than eq {tenure_per_cut[1]}"
        elif i > tenure_per_cut[1] and i <= tenure_per_cut[2]:
            yy= f"2_{tenure_per_cut[1]} _less than eq {tenure_per_cut[2]}"
        elif i > tenure_per_cut[2] and i <= tenure_per_cut[3]:
            yy= f"3_{tenure_per_cut[2]} _less than eq {tenure_per_cut[3]}"
        elif i > tenure_per_cut[3] and i <= tenure_per_cut[4]:
            yy= f"4_{tenure_per_cut[3]} _less than eq {tenure_per_cut[4]}"
        elif i > tenure_per_cut[4] and i <= tenure_per_cut[5]:
            yy= f"5_{tenure_per_cut[4]} _less than eq {tenure_per_cut[5]}"
        elif i > tenure_per_cut[5] and i <= tenure_per_cut[6]:
            yy= f"6_{tenure_per_cut[5]} _less than eq {tenure_per_cut[6]}"
        elif i > tenure_per_cut[6] and i <= tenure_per_cut[7]:
            yy= f"7_{tenure_per_cut[6]} _less than eq {tenure_per_cut[7]}"
        elif i > tenure_per_cut[7] and i <= tenure_per_cut[8]:
            yy= f"8_{tenure_per_cut[7]} _less than eq {tenure_per_cut[8]}"
        elif i > tenure_per_cut[8]:
            yy=f"9_grtr than eq {tenure_per_cut[8]}"
        tenure_bands.append(yy)

    #creating a new column in the df so we can do a groupBy on it    
    data['tenure_bands'] = pd.Series(tenure_bands)

    #trying to calculate count and event rate for each band
    pop = data.groupby('tenure_bands')['customerID'].count()
    rate = data.groupby('tenure_bands')['Churn'].mean()

    pop.to_csv(f"C:/Users/savin/OneDrive/Desktop/Spyder projects/for bivariate churn project/{var}_pop_cnt.csv")
    rate.to_csv(f"C:/Users/savin/OneDrive/Desktop/Spyder projects/for bivariate churn project/{var}_rate.csv")

    return pop, rate



data["TotalCharges"] = pd.to_numeric(data["TotalCharges"], errors="coerce")


bivariate("TotalCharges")
