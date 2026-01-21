import numpy as np;
import pandas as pd;
import matplotlib.pyplot as plt;

#Loading a CSV file into a DataFrame
df = pd.read_csv("./11 RealAnalysis/tips.csv");

#Displaying the first 5 rows of the DataFrame
print(df.head());

average_tip = df['tip'].mean();
print(f"Average tip amount: {average_tip}");

#plot
plt.scatter(df['total_bill'], df['tip'], color='blue', alpha=0.5);
plt.title('Total Bill vs Tip Amount');
plt.xlabel('Total Bill');
plt.ylabel('Tip Amount');
plt.show();

#Day vs Time graph
dayCount = df["day"].value_counts();

#Bar chart
plt.figure();
plt.bar(dayCount.index, dayCount.values, color='green', alpha=0.7);
plt.title('Number of customers per Day');
plt.xlabel('Day of the Week');
plt.ylabel('count');
plt.show();

#Stacked Bar Chart for Day and Time
day_time_count = df.groupby(['day', 'time']).size().unstack();
day_time_count.plot(kind='bar', stacked=True, alpha=0.7);
plt.title('Number of customers per Day and Time');
plt.xlabel('Day of the Week');
plt.ylabel('count');
plt.legend(title='Time');
plt.show();

#line graph  visit by day (lunch vs dinner)
plt.figure();
plt.plot(day_time_count.index, day_time_count['Lunch'], marker='o', label='Lunch');
plt.plot(day_time_count.index, day_time_count['Dinner'], marker='o', label='Dinner');
plt.title('Number of customers per Day (Lunch vs Dinner)');
plt.xlabel('Day of the Week');
plt.ylabel('count');
plt.legend();
plt.show();