from xgboost import XGBRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import GridSearchCV

def get_model(model_name, param_grid = None):

    if model_name == "XGB":
         return XGBRegressor(n_estimators=700, learning_rate=0.1, max_depth=5)
    elif model_name == "RF":
        return RandomForestRegressor(n_estimators=300,max_depth=None,min_samples_leaf=1,min_samples_split=2)
    elif model_name == "Grid_XGB":
        model = XGBRegressor()
        return GridSearchCV(estimator=model, param_grid=param_grid, scoring='neg_mean_absolute_percentage_error', cv=5)
    elif model_name == "Grid_RF":
        model = RandomForestRegressor()
        return  GridSearchCV(estimator=model, param_grid=param_grid,scoring='neg_mean_absolute_percentage_error', cv=3)
    return None