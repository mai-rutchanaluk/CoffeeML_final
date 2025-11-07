from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib
# โหลด pipeline และโมเดล
preprocess = joblib.load("preprocess.pkl")
model = joblib.load("knn_model_k9.pkl")
# สร้าง FastAPI app
app = FastAPI(title="Coffee Health Prediction API")
# โครงสร้างข้อมูล input (Schema)
class CoffeeInput(BaseModel):
   Age: int
   Gender: str
   Coffee_Intake: float
   Caffeine_mg: float
   Sleep_Hours: float
   BMI: float
   Heart_Rate: int
   Physical_Activity_Hours: float
   Smoking: int
   Alcohol_Consumption: int
   Occupation: str
# สร้าง endpoint สำหรับ prediction
@app.post("/predict")
def predict_health(data: CoffeeInput):
   # แปลง input เป็น DataFrame 1 แถว
   df = pd.DataFrame([data.dict()])
   # แปลงด้วย pipeline
   X = preprocess.transform(df)
   # พยากรณ์
   prediction = model.predict(X)[0]
   # ส่งผลลัพธ์กลับ
   return {"Predicted_Sleep_Quality": prediction}
