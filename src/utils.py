import os
import sys
import numpy as np
import pandas as pd
from src.exception import custom_exceptation
import dill
from sklearn.metrics import r2_score

def save_object(file_path,obj):
  try:
        dir_path=os.path.dirname(file_path)
        os.makedirs(dir_path,exist_ok=True)
        with open(file_path,"wb") as file_obj:
          dill.dump(obj,file_obj)
  except Exception as e:
            raise custom_exceptation(e,sys)

def evaluate_model(X,Y,X_test,Y_test,model):
     try:
        report={}
        for m in range(len(list(models))):
          models=list(model.values())[m]
          models.fit(X,Y)

          y_train_pred=models.predict(x_train)
          y_test_pred=models.predict(x_test)

          train_model_score=r2_score(Y,y_train_pred)
          test_model_score=r2_score(Y_test,y_test_pred)

          report[list(model.values())[m]]=test_model_score
        return report
      except Exception as e:
                  raise custom_exceptation(e,sys)