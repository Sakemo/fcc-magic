import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from imblearn.over_sampling import RandomOverSampler

# Naming columns
cols = ["Lenght", "Width", "Size", "Conc", "Conc1", "Asym", "3Long", "Trans", "Alpha", "Dist", "class"]
df = pd.read_csv("magic04.data", names=cols)
df.head()

# Coverting letters to numbers
df["class"] = (df['class'] == 'g').astype(int) # Gamma will be one

# Classification Study in Machine Learning.
## Supervisioned Learning
fig, axes = plt.subplots(nrows=4, ncols=3, figsize=(15, 12))
axes = axes.flatten()

for i, label in enumerate(cols[:-1]):
    axes[i].hist(df[df["class"]==1][label], color='blue', label='gamma', alpha=0.7, density=True)
    axes[i].hist(df[df["class"]==0][label], color='red', label='non-gamma', alpha=0.7, density=True)
    axes[i].set_title(label)
    axes[i].set_ylabel("Probability")
    axes[i].set_xlabel(label)
    axes[i].legend()
plt.tight_layout()
# plt.show()

# Train, validation and test datasets
train, valid, test = np.split(df.sample(frac=1), [int(0.6*len(df)), int(0.8*len(df))])

def scale_dataset(dataframe, oversample=False):
    # Check if dataframe is a numpy.ndarray
    if isinstance(dataframe, np.ndarray):
        x = dataframe[:, :-1]
        y = dataframe[:, -1]
    else:
        x = dataframe[dataframe.columns[:-1]].values
        y = dataframe[dataframe.columns[-1]].values

    scaler = StandardScaler()
    x = scaler.fit_transform(x)

    if oversample:
        ros = RandomOverSampler()
        x, y = ros.fit_resample(x, y)

    data = np.hstack((x, np.reshape(y, (-1, 1))))

    return data, x, y

train, x_train, y_train = scale_dataset(train, oversample=True)
valid, x_valid, y_valid = scale_dataset(train, oversample=False)
test, x_test, y_test = scale_dataset(train, oversample=False)

