FROM python:3.11

WORKDIR /streamlit_prototype

COPY requirements.txt .

RUN pip install -r requirements.txt

COPY . .

CMD ["streamlit", "run", "app/app.py"]