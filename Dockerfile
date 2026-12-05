FROM python:3.12-slim
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1 FASTMCP_STATELESS_HTTP=true
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY server.py catalog.py ./
COPY skills/ skills/
COPY agents/ agents/
COPY loops/ loops/
COPY standards/ standards/
COPY templates/ templates/
COPY config/ config/
COPY validation/ validation/
COPY docs/workflow-contract.md docs/workflow-contract.md
RUN useradd --system --uid 10001 appuser
USER 10001
EXPOSE 8080
CMD ["sh", "-c", "exec fastmcp run server.py:mcp --transport http --host 0.0.0.0 --port ${PORT:-8080} --path /mcp"]
