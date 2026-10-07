FROM python:3.12-slim
WORKDIR /app
COPY . /app
RUN pip install --no-cache-dir .
USER 10001:10001
ENTRYPOINT ["python", "-m", "terraguard_iac"]
