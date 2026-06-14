FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Non-root User für Sicherheit
RUN useradd -m streamlit

# Dependencies zuerst
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Code kopieren und Berechtigungen direkt setzen
COPY --chown=streamlit:streamlit . .
USER streamlit

EXPOSE 8501
CMD ["streamlit", "run", "app/group_assignment.py", "--server.address=0.0.0.0", "--server.headless=true"]
