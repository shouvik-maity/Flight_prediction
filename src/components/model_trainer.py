import sys
import os
from dataclasses import dataclass
from dataclasses import dataclass
from src.exception import custom_exceptation
from src.logger import logging
from sklearn.linear_model import LinearRegression,Ridge,Lasso,ElasticNet
from sklearn.svm import SVR
from sklearn.tree import DecisionTreeRegressor
from sklearn.neighbors import KNeighborsRegressor
from sklearn.ensemble import RandomForestRegressor,AdaBoostRegressor,GradientBoostingRegressor
from catboost import CatBoostRegressor
from xgboost import XGBRegressor
from sklearn.metrics import mean_squared_error,r2_score,mean_absolute_error
from sklearn.model_selection import RandomizedSearchCV,train_test_split
from src.utils import save_object,evaluate_model

@dataclass
class ModelTrainerConfig:
  trained_model_path=os.path.join('artifacts','model.pkl')

class ModelTrainer:
  def __init__(self):
    self.model_trainer_config=ModelTrainerConfig
  def initiate_model_trainer(self,train_arr,test_arr,preprocessor_path):
    try:
      logging.info('Splitting Train & Test Input')
      x_train,y_train,x_test,y_test=(train_arr[:,:-1],train_arr[:,-1],test_arr[:,:-1],test_arr[:,-1])

      models={
        "LinearRegression":LinearRegression(),
        "Ridge":Ridge(),
        "Lasso":Lasso(),
        "ElasticNet":ElasticNet(),
        "SVR":SVR(),
        "DecisionTreeRegressor":DecisionTreeRegressor(),
        "KNeighborsRegressor":KNeighborsRegressor(),
        "RandomForestRegressor":RandomForestRegressor(),
        "AdaBoostRegressor":AdaBoostRegressor(),
        "GradientBoostingRegressor":GradientBoostingRegressor(),
        "CatBoostRegressor":CatBoostRegressor(),
        "XGBRegressor":XGBRegressor(),
      }
      model_report:dict=evaluate_model(X=x_train,Y=y_train,X_test=x_test,Y_test=y_test,model=models)

      best_model_score=max(sorted(model_report.values()))

      
    except Exception as e:
          raise custom_exceptation(e,sys)