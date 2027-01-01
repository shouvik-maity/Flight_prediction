import sys
from dataclasses import dataclass

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute  import SimpleImputer
from sklearn.preprocessing import OneHotEncoder,StandardScaler
from sklearn.pipeline import Pipeline
from src.utils import save_object
import os

from src.exception import custom_exceptation
from src.logger import logging

@dataclass
class DataTransformationConfig:
  preprocessor_obj_file_path=os.path.join('artifacts','preprocessor.pkl')

class DataTransformation:
  def __init__(self):
    self.data_transformation_config=DataTransformationConfig()
  def get_data_transformer_obj(self):
    try:
      numerical_features=['Month','tavg','tmin','tmax','pres']
      categorical_features=['city']
      num_pipeline=Pipeline(
        steps=[
          ('imputer',SimpleImputer(strategy='median')),
          ('scaler',StandardScaler()),
        ]
      )
      logging.info('Numerical Encoding Completed')
      cat_pipeline=Pipeline(
        steps=[
          ('imputer',SimpleImputer(strategy='most_frequent')),
          ('OneHotEncoder',OneHotEncoder(handle_unknown='ignore',sparse_output=False))
        ]
      )
      logging.info('Categorical Encoding Completed')
      preprocessor=ColumnTransformer(
          [
            ('num_pipeline',num_pipeline,numerical_features),
            ('cat_pipeline',cat_pipeline,categorical_features)
          ]
      )
      return preprocessor
    except Exception as e:
      raise custom_exceptation(e,sys)
  def initiate_data_transformation(self,train_path,test_path):
    try:
       train_df=pd.read_csv(train_path)
       test_df=pd.read_csv(test_path)
       logging.info('Reading Train and Test')
       logging.info("Obtaining Preporcessor object")
       preprocessor_obj=self.get_data_transformer_obj()
       target_feature='prcp'
       input_feature_train_df=train_df.drop(columns=[target_feature])
       target_feature_train_df=train_df[target_feature]

       input_feature_test_df=test_df.drop(columns=[target_feature])
       target_feature_test_df=test_df[target_feature]
       logging.info('Applying preprocessor object to train and test dataset')
       input_feature_train_arr=preprocessor_obj.fit_transform(input_feature_train_df)
       input_feature_test_arr=preprocessor_obj.transform(input_feature_test_df)
       train_arr=np.c_[input_feature_train_arr,np.array(target_feature_train_df)]
       test_arr=np.c_[input_feature_test_arr,np.array(target_feature_test_df)]

       save_object(
          file_path=self.data_transformation_config.preprocessor_obj_file_path,
          obj=preprocessor_obj
       )
       return(
          train_arr,
          test_arr,
          self.data_transformation_config.preprocessor_obj_file_path,
       )
    except Exception as e:
          raise custom_exceptation(e,sys)