FROM python:3.12-slim AS build
WORKDIR /app
COPY pyproject.toml ./
COPY src ./src
RUN pip install --no-cache-dir .

FROM python:3.12-slim
RUN useradd --create-home --uid 10001 appuser
WORKDIR /app
COPY --from=build /usr/local /usr/local
USER appuser
ENTRYPOINT ["python", "-c", "from train.baseline import predict_priority; print(predict_priority('500 hatası'))"]
