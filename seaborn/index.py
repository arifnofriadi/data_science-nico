import seaborn as sns
import matplotlib.pyplot as plt
from seaborn import load_dataset

data = load_dataset("iris")

# latihaan
sns.set_theme(style="darkgrid", color_codes=True)
sns.set_palette("pastel")

# pairplot
# sns.pairplot(data, hue="species", diag_kind="kde", palette="viridis")

# violin plot
sns.violinplot(x="species", y="petal_length", data=data, palette="muted")
plt.title("Distribusi Kelopak per Spesies")
plt.xlabel("Spesies")
plt.ylabel("Panjang Kelopak (cm)")

# heatmap
corr_matrix = data.corr(numeric_only=True)

# sns.heatmap(corr_matrix, annot=True, cmap="coolwarm", linewidths=0.5)
# plt.title("Heatmap korelasi antar variable iris dataset")

plt.show()