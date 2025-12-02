import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
from sklearn.metrics import mean_absolute_percentage_error, r2_score
from sklearn.model_selection import train_test_split
from model import get_model
from fun import *
from datetime import datetime
pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', None)
filename = "/Users/liushiwen/Desktop/大四上/機器學習導論/compete/code/record.txt"
def pprint(output = '\n', show_time = False): # print and fprint at the same time
    global filename
    print(output)
    with open(filename, 'a') as f:
        if show_time:
            f.write(datetime.now().strftime("[%Y-%m-%d %H:%M:%S] "))

        f.write(str(output))
        f.write('\n')

data = pd.read_csv("/Users/liushiwen/Desktop/大四上/機器學習導論/compete/data/30_Training Dataset_V2/training_data.csv")

origin_data = data.copy()

data['county'] = data['縣市'] + data['鄉鎮市區']

# Produce [price encoding map]
alpha = 1.0
mean_target = data.groupby('county')['單價'].mean()
count_target = data.groupby('county')['單價'].count()
smoothed_mean = (mean_target * count_target + alpha * data['單價'].mean()) / (count_target + alpha)
encoding_map = smoothed_mean.to_dict()

# [Preprocessed data]
data = preprocess(data,encoding_map, origin_data)

# Split the data into training, validation, and test sets
X = data.drop(['單價','車位面積'], axis=1)
y = data['單價']

test_size = 0.4
random_state = 42
X_train, X_temp, y_train, y_temp = train_test_split(X, y, test_size=test_size, random_state=random_state)
X_val, X_test, y_val, y_test = train_test_split(X_temp, y_temp, test_size=0.5, random_state=random_state)

# model_list = ["XGB", "RF"]
model_list = []
val_flag = True
test_flag = False

pprint("", show_time=True)
pprint("[PURPOSE]")
purpose = """
"""
if len(purpose) < 5:
    purpose = input("what is the purpose of this test?\n")
pprint(f"{purpose}")

# Model running
for model_name in model_list:
    model = get_model(model_name)
    pprint(f"model [{model_name}]====================")
    model.fit(X_train, y_train)
    train_pred = model.predict(X_train)
    # Evaluation
    mape = mean_absolute_percentage_error(y_train, train_pred)
    r2 = r2_score(y_train, train_pred)
    pprint(">>>[Training]")
    pprint(f"MAPE: {mape}")
    pprint(f"R2: {r2}")
    pprint('')

    # Evaluation
    if val_flag:
        val_pred = model.predict(X_val)
        mape = mean_absolute_percentage_error(y_val, val_pred)
        r2 = r2_score(y_val, val_pred)
        pprint(">>>[Validation]")
        pprint(f"MAPE: {mape}")
        pprint(f"R2: {r2}")
        pprint('')

    # Evaluation
    if test_flag:
        test_pred = model.predict(X_test)
        mape = mean_absolute_percentage_error(y_test, test_pred)
        r2 = r2_score(y_test, test_pred)
        pprint(">>>[Testing]")
        pprint(f"MAPE: {mape}")
        pprint(f"R2: {r2}")
        pprint('')
