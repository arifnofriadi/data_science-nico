import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# membuat data time series
dates = pd.date_range('2025-01-01', periods=30, freq='D')
values = np.random.randn(30).cumsum() + 100

# membuat data frame time series
ts_df = pd.DataFrame({
    'Date': dates,
    'Value': values
})

print("Time Series Data Frame:")
print(ts_df.head())

# plot time series
plt.figure(figsize=(10, 6))
plt.plot(ts_df['Date'], ts_df['Value'], marker='o', linewidth=2, markersize=4)
plt.title('Time Series Data')
plt.xlabel('Tanggal')
plt.ylabel('Nilai')
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

# analisis statistik dasar
print(f"\nMean: {np.mean(ts_df['Value']):.2f}")
print(f"Median: {ts_df['Value'].median():.2f}")
print(f"Standar Deviasi: {np.std(ts_df['Value']):.2f}")
print(f"Min Value: {ts_df['Value'].min():.2f}")
print(f"Max Value: {ts_df['Value'].max():.2f}")

print("\nSelesai!")