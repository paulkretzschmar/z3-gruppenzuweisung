FROM python:3.11

WORKDIR /app
ENV PYTHONPATH=/app

COPY . /app/streamlit_prototype

RUN pip install -r /app/streamlit_prototype/requirements.txt

CMD ["streamlit", "run", "streamlit_prototype/app/group_assignment.py"]
