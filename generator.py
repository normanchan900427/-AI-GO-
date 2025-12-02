import pandas as pd
from fun import *

def gen_distance_txt(df, path_to_external, txt_folder):
    start_time = time.time()
    paths = get_external_pathes(path_to_external, True, False)
    print("==========Paths==========")
    print(paths)

    length = [0.001, 0.00316, 0.01, 0.0316]
    name = [100, 316, 1000, 3160]
    for path in paths:
        for jj in range(len(length)):
            temp_time = time.time()

            file = open(f'{txt_folder}{path[:-4]}{name[jj]}.txt', 'w')
            ext = pd.read_csv(path_to_external+path)
            for ii in range(df.shape[0]):
                result = find_closest_point(ext, df['latitude'][ii], df['longitude'][ii], 'lat', 'lng', length[jj])
                file.write(f"{ii}: {result}\n")
            end_time = time.time()
            elapsed_time = end_time - temp_time
            # Print the elapsed time
            print(f"Time taken for {path}: {elapsed_time} seconds")
    end_time = time.time()
    elapsed_time = end_time - start_time
    # Print the elapsed time
    print(f"Total time: {elapsed_time} seconds")

def get_txt_pathes(directory_path):
    # Get a list of all files in the directory
    all_files = os.listdir(directory_path)
    # Filter out only the CSV files
    csv_files = [file for file in all_files if file.endswith('.txt')]
    # Loop through each CSV file and perform desired operations
    return csv_files

def gen_total_features(df, txt_folder):
    # The most simple feature of df
    txts = get_txt_pathes(txt_folder)
    for txt in txts:
        file_path = f'{txt_folder}{txt}'
        df = read_and_calculate_totals(file_path, df, txt[:-4])
    return df

def i_column_by_indices(df, index_list, column_name):
    # Calculate the sum of column 1 for the specified indices
    i_column = df.loc[index_list, column_name]
    return i_column

# def read_txt_get_column(file_path):
#     dict_i = {}
#     # Read the text file
#     with open(file_path, 'r') as file:
#         lines = file.readlines()
#     # Iterate over lines and calculate totals
#     for i, line in enumerate(lines):
#         # Extract the list of numbers from each line
#         numbers_str = line.strip().split(': ')[1][1:-2].split(', ')
#         # Convert strings to integers, ignoring empty strings
#         numbers = [int(num) for num in numbers_str if num]
#         dict_i[i] = numbers
#     return dict_i

def read_txt_get_column(file_path):
    dict_i = {}
    # Read the text file
    with open(file_path, 'r') as file:
        lines = file.readlines()
    # Iterate over lines and calculate totals
    for i, line in enumerate(lines):
        # Split the line to get the part after ': '
        data_part = line.split(': ')[1]
        # Extract the list of numbers from each line
        numbers_str = data_part.strip()[1:-1].split(', ')
        # Convert strings to integers, ignoring empty strings
        numbers = [int(num) for num in numbers_str if num]
        dict_i[i] = numbers
    return dict_i

def read_and_calculate_totals(file_path, df, col_name):
    # Read the text file
    with open(file_path, 'r') as file:
        lines = file.readlines()
    # Create a dictionary to store totals for each row
    row_totals = {}
    # Iterate over lines and calculate totals
    for i, line in enumerate(lines):
        # Extract the list of numbers from each line
        numbers_str = line.strip().split(': ')[1][1:-2].split(', ')
        # Convert strings to integers, ignoring empty strings
        numbers = [int(num) for num in numbers_str if num]
        # Calculate the total number for the row
        total = len(numbers)
        row_totals[i] = total
    # Convert the dictionary to a DataFrame
    totals_df = pd.DataFrame(list(row_totals.items()), columns=['row', col_name])
    # Merge the totals DataFrame with the given DataFrame based on the row index
    result_df = pd.merge(df, totals_df, left_index=True, right_on='row', how='left')
    # Drop the additional 'row' column
    result_df = result_df.drop('row', axis=1)
    return result_df

def gen_trainstation(df, txt_folder, ext_folder):
    name = "火車站點資料"
    gen_col_name = "sum_train_level"

    ext_df = pd.read_csv(f"{ext_folder}{name}.csv")
    list_dist = [100, 316, 1000, 3160]
    for dist in list_dist:
        df[f'{gen_col_name}{dist}'] = 0  # Initialize the new column with zeros
        txt_dict = read_txt_get_column(txt_folder+f"{name}{dist}.txt")
        for ii in range(df.shape[0]):
            list_index = txt_dict[ii]
            sum_value = (6 - ext_df.loc[list_index, '車站級別']).sum() # get txt data of train station
            df.at[ii, f'{gen_col_name}{dist}'] = sum_value  # Update the new column
    return df

def gen_total_bike(df, txt_folder, ext_folder):
    name = "腳踏車站點資料"
    gen_col_name = "total_bike"

    ext_df = pd.read_csv(f"{ext_folder}{name}.csv")
    list_dist = [100, 316, 1000, 3160]
    for dist in list_dist:
        df[f'{gen_col_name}{dist}'] = 0  # Initialize the new column with zeros
        txt_dict = read_txt_get_column(txt_folder+f"{name}{dist}.txt")
        for ii in range(df.shape[0]):
            list_index = txt_dict[ii]
            sum_value = ext_df.loc[list_index, '腳踏車可租借數量'].sum() # get txt data of train station
            df.at[ii, f'{gen_col_name}{dist}'] = sum_value  # Update the new column
    return df

def gen_new_lat_lng(df):
    df['lat_new'] = (df['latitude'] - df['latitude'].min())/(df['latitude'].max()- df['latitude'].min())*1000
    df['lng_new'] = (df['longitude'] - df['longitude'].min())/(df['longitude'].max()- df['longitude'].min())*1000
    return df

def drop_cols(df, list_col):
    return df.drop(columns = list_col)

def twd97_to_wgs84(row):
    easting = row['橫坐標']  # Replace with the actual column name in your DataFrame
    northing = row['縱坐標']  # Replace with the actual column name in your DataFrame

    # Convert TWD97 coordinates to WGS84
    transformer = Transformer.from_crs("EPSG:3826", "EPSG:4326")
    return transformer.transform(easting, northing)

def gen_lat_lng(df):
    df[['latitude', 'longitude']] = df.apply(twd97_to_wgs84, axis=1, result_type='expand')
    return df

if __name__ == "__main__":
    print('hello')
    # # gen_distance_txt, this does not affect DF.
    # txt_folder = "/Users/liushiwen/Desktop/大四上/機器學習導論/compete/own/"
    # path_to_external = "/Users/liushiwen/Desktop/大四上/機器學習導論/compete/data/30_Training Dataset_V2/external_data/"
    # df = pd.read_csv("/Users/liushiwen/Desktop/大四上/機器學習導論/compete/data/30_Training Dataset_V2/training_data.csv")
    df = pd.read_csv("/Users/liushiwen/Desktop/大四上/機器學習導論/compete/own/my_train.csv")

    # Gen lat, lng for input data
    # df = gen_lat_lng(df)

    # Gen distance map(txt file)
    # gen_distance_txt(df, path_to_external,txt_folder)

    # # Gen the first external feature, total point of each facilities.
    txt_folder = '/Users/liushiwen/Desktop/大四上/機器學習導論/compete/own/train_distance/'
    # df = gen_total_features(df, txt_folder)

    # Gen the second external feature, sum up train_level.
    ext_folder = "/Users/liushiwen/Desktop/大四上/機器學習導論/compete/data/30_Training Dataset_V2/external_data/"
    # df = gen_trainstation(df, txt_folder, ext_folder)

    # Gen new lat, lng
    # df = gen_new_lat_lng(df)

    # Gen total number of bikes
    # df = gen_total_bike(df, txt_folder, ext_folder)


    # Drop no need columns
    # list_col = ['lat_new','lng_new']
    # df = drop_cols(df, list_col)
    print(df.columns)
    print(df.shape)
    print(df[['total_bike100', 'total_bike316', 'total_bike1000']])
    


