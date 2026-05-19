FROM python:3.12-slim

WORKDIR /app

ENV PYTHONPATH=/app

# install dependencies
COPY app/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# copy project
COPY app ./app

# run fastapi
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]