FROM python:3.12-slim
COPY . .
RUN pip install -r requiremens.txt
ENTRYPOINT [ "python", "app.py" ]