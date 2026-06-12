FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app \
    STREAMLIT_SERVER_PORT=8501 \
    STREAMLIT_SERVER_HEADLESS=true \
    STREAMLIT_SERVER_ADDRESS=0.0.0.0 \
    HOME=/home/streamlit

WORKDIR /app

RUN groupadd -r streamlit && useradd -m -r -g streamlit streamlit

COPY requirements.txt /app/streamlit_prototype/requirements.txt
RUN pip install --no-cache-dir -r /app/streamlit_prototype/requirements.txt

COPY . /app/streamlit_prototype

RUN chown -R streamlit:streamlit /app
USER streamlit

EXPOSE 8501

CMD ["streamlit", "run", "streamlit_prototype/app/group_assignment.py"]
