from sklearn.linear_model import LinearRegression
import pytest
import pandas as pd
from pathlib import Path
import joblib

def train_save_model(dataset_path:Path,model_out_path:Path):
    df=pd.read_csv(dataset_path)
    X=df[['feature']]
    y=df['label']

    model=LinearRegression()
    model.fit(X,y)

    joblib.dump(model,model_out_path)
    return model

#test with tmp_path
def test_train_save_model(tmp_path:Path):
    test_dataset_path=tmp_path/"train.csv"
    test_model_path=tmp_path/"model.pkl"

    fake_data=pd.DataFrame({
        'feature':[1,2,3,4,5],
        'label':[3,5,7,9,11]
    })

    fake_data.to_csv(test_dataset_path,index=False)
    trained_model=train_save_model(dataset_path=test_dataset_path,
                                   model_out_path=test_model_path)
    assert test_model_path.exists()
    assert test_dataset_path.exists()
    prediction=trained_model.predict([[6]])
    assert round(prediction[0])==13
    
