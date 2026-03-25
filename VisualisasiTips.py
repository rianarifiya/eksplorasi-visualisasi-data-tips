import pandas as pd
import matplotlib.pyplot as plt

# load data
data = pd.read_csv("tips.csv")

# hitung jumlah gender
gender_counts = data['sex'].value_counts()

# ubah ke persentase
gender_percent = gender_counts / gender_counts.sum() * 100

# visualisasi bar plot
plt.figure()
gender_percent.plot(kind='bar')

plt.title('Persentase Laki-laki vs Perempuan yang Memberi Tips')
plt.xlabel('Gender')
plt.ylabel('Persentase (%)')
plt.xticks(rotation=0)

for i, v in enumerate(gender_percent):
    plt.text(i, v, f"{v:1f}%", ha='center')

plt.show()