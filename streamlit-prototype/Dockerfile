FROM python:3.11

WORKDIR /streamlit-prototype

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["streamlit", "run", "app/main.py"]