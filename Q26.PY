print("Gagan jha")
print("E.no.-03217702024")
print()

import matplotlib.pyplot as plt
activities = ['Study', 'Sleep', 'Exercise', 'Leisure']
time = [8, 7, 2, 7]
plt.pie(time, labels=activities, autopct='%1.1f%%')
plt.title("Daily Routine")
plt.show()
