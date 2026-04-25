import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

prices = pd.read_csv("NVDA_close.txt", header=None).squeeze("columns")
prices_arr = np.array(prices)
N = len(prices_arr)
x = list(range(1, N + 1))
plt.plot(x, prices_arr)
plt.title("NVDA Closing Price")
plt.xlabel("Trading Day")
plt.ylabel("Closing Price")
plt.savefig("NVDA_closing_price.png")
plt.show()
