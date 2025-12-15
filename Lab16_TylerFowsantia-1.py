"""
File Name: Lab16_TylerFowsantia-1

Author: Tyler Fowsantia

Purpose: Plotting the unemployment rate on a graph

Date: 12/14/2025
"""

from pathlib import Path
import csv
from datetime import datetime

import matplotlib.pyplot as plt

#I don't the question asked for the .csv file included but it was just the same from the Lab 16 datasets
path = Path('LabWork/Lab16_TF-1/OHUR.csv')
lines = path.read_text(encoding='utf-8').splitlines()

reader = csv.reader(lines)
header_row = next(reader)
print(header_row)
print('---------')

dates, unemploy_rate = [], []
for row in reader:
    current_date = datetime.strptime(row[0], "%Y-%m-%d")
    rate = float(row[1])
    dates.append(current_date)
    unemploy_rate.append(rate)


plt.style.use('seaborn-v0_8')
fig, ax = plt.subplots()
ax.plot(dates, unemploy_rate, color='blue')

ax.set_title("Ohio Unemployment Rate (by Month): 1976 - 2022", fontsize=24)
ax.set_xlabel('Date', fontsize=16)
fig.autofmt_xdate()
ax.set_ylabel('Unemployment Rate', fontsize=16)
ax.tick_params(labelsize=16)

plt.show()