import numpy as np
import pandas as pd

prices = pd.read_csv("NVDA_close.txt", header=None).squeeze("columns")
prices_arr = np.array(prices)
print("Mean:", np.mean(prices_arr))
print("Std Dev:", np.std(prices_arr))
