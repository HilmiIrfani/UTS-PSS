FROM python:3.12

WORKDIR /code

COPY . .

RUN pip install -r requirements.txt

ENV PYTHONPATH=/code

CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]