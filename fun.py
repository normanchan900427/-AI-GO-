from sklearn.preprocessing import OrdinalEncoder
import pandas as pd
import pyproj
import os
from pyproj import Transformer
import time
import numpy as np

def adding_distance_data(df, path, ):

    pass
def preprocess(df,encoding_map, origin_data, encode_flag = False):
    df['county'] = df['縣市'] + df['鄉鎮市區']
    df = df.drop(['備註','路名'],axis=1)
    usedistrict_order = [['None','其他','農','工','商','住']]
    df['使用分區'] = OrdinalEncoder(categories=usedistrict_order).fit_transform(df[['使用分區']])
    material_order = [['其他','磚造','加強磚造','鋼筋混凝土造','鋼骨造','鋼筋混凝土加強磚造']]
    df['主要建材'] = OrdinalEncoder(categories=material_order).fit_transform(df[['主要建材']])
    building_order = [['透天厝','公寓(5樓含以下無電梯)','華廈(10層含以下有電梯)','住宅大樓(11層含以上有電梯)']]
    df['建物型態'] = OrdinalEncoder(categories=building_order).fit_transform(df[['建物型態']])
    use_order = [['其他','住工用','國民住宅','商業用','廠房','工業用','住家用','集合住宅','一般事務所','住商用','辦公室','店鋪']]
    df['主要用途'] = OrdinalEncoder(categories=use_order).fit_transform(df[['主要用途']])
    # target encode + laplace smoothing
    df['county_encode'] = df['county'].map(encoding_map)
    df = df.drop(['ID','縣市','鄉鎮市區','county'],axis=1)
    if not encode_flag:
        df = df.drop(['county_encode'],axis=1)

    # if df.isnull().sum().sum() == 0: # Training df
    #     # print("this is training df")
    #     return df
    # train_city_mean = origin_data.groupby('縣市')['單價'].mean()
    # for index, row in df.iterrows():
    #     if pd.isna(row['county_encode']):
    #         city = row['縣市']
    #         if city in train_city_mean:
    #             df.at[index, 'county_encode'] = train_city_mean[city]
    #         else:
    #             df.at[index,'county_encode'] = origin_data['單價'].mean()
    # if not encode_flag:
    #     df = df.drop(['county_encode'],axis=1)

    return df

def twd97_to_wgs84(row):
    easting = row['橫坐標']  # Replace with the actual column name in your DataFrame
    northing = row['縱坐標']  # Replace with the actual column name in your DataFrame

    # Convert TWD97 coordinates to WGS84
    transformer = Transformer.from_crs("EPSG:3826", "EPSG:4326")
    return transformer.transform(easting, northing)

def testtime():
    start_time = time.time()
    end_time = time.time()
    elapsed_time = end_time - start_time
    # Print the elapsed time
    print(f"Time taken: {elapsed_time} seconds")

def find_closest_point(df, x, y, x_column, y_column, tolerance=0.1):
    x_diff = df[x_column] - x
    y_diff = df[y_column] - y

    distances = np.sqrt(x_diff**2 + y_diff**2)

    closest_rows = np.where(distances < tolerance)[0]

    return closest_rows.tolist()

def get_external_pathes(directory_path, show_shape = True, show_column = True):
    # Get a list of all files in the directory
    all_files = os.listdir(directory_path)
    # Filter out only the CSV files
    csv_files = [file for file in all_files if file.endswith('.csv')]
    # Loop through each CSV file and perform desired operations
    for csv_file in csv_files:
        # Construct the full path to the CSV file
        file_path = os.path.join(directory_path, csv_file)
        # Read the CSV file into a DataFrame
        df = pd.read_csv(file_path)
        # Do something with the DataFrame, for example, print its shape
        mes = f"File: {csv_file}"
        if show_shape:
            mes += f", Shape: {df.shape}"
        if show_column:
            mes += f", Columns: {df.columns}"
        print(mes)
    return csv_files

def i_column_by_indices(df, index_list, column_name):
    # Calculate the sum of column 1 for the specified indices
    i_column = df.loc[index_list, column_name]
    return i_column

if __name__ == "__main__":
    print('hello')
    print(twd97_to_wgs84(295794, 2763966))