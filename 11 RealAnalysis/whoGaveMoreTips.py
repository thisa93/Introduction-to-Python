import numpy as np;
import pandas as pd;
import matplotlib.pyplot as plt;

#Loading a CSV file into a DataFrame
df = pd.read_csv("./11 RealAnalysis/tips.csv");

#Displaying the first 5 rows of the DataFrame
print(df.head());

#total tips by gender
gender_tips=df.groupby('sex')['tip'].sum();

plt.figure();
plt.bar(gender_tips.index, gender_tips.values, color=['pink', 'lightblue'], alpha=0.7);
plt.title('Total Tips by Gender');
plt.xlabel('Gender');
plt.ylabel('Total Tips');
plt.show();

#total tips by gender and day
gender_day_tips = df.groupby(['sex', 'day'])['tip'].sum().unstack();
gender_day_tips.plot(kind='bar', stacked=True, alpha=0.7);
plt.title('Total Tips by Gender and Day');
plt.xlabel('Dau');
plt.ylabel('Total Tips');  
plt.show();

#Total tips by gender and time
gender_day_tips = df.groupby(['sex', 'time'])['tip'].sum().unstack();
gender_day_tips.plot(kind='bar', stacked=True, alpha=0.7);
plt.xlabel('Time');
plt.ylabel('Total Tips');
plt.title('Total Tips by Gender and Time');
plt.show();

#COMBINED VIEW: DAY + TIME + GENDER
pivot_table =pd.pivot_table(df, values='tip', index=['day', 'time'], columns='sex', aggfunc='sum', fill_value=0);
pivot_table.plot(kind='bar', stacked=True, alpha=0.7);
plt.title('Total Tips by Day, Time, and Gender');
plt.xlabel('Day and Time');
plt.ylabel('Total Tips');
plt.legend(title='Gender');
plt.show(); 