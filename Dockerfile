# 1) Base image
FROM python:3.10-slim
# 2) ทำงานใน /app
WORKDIR /app
# 3) เตรียม dependency ให้ไว (copy เฉพาะ requirements ก่อน)
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r requirements.txt
# 4) คัดลอกโค้ดและโมเดลเข้ามาใน image
COPY app.py /app/app.py
COPY preprocess.pkl /app/preprocess.pkl
COPY knn_model_k9.pkl /app/knn_model_k9.pkl
# 5) เปิดพอร์ตที่แอปรัน (ภายใน container จะใช้ 8000)
EXPOSE 8000
# 6) คำสั่งรัน FastAPI ด้วย uvicorn
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
