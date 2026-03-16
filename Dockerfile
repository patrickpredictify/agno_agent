FROM python:3.11-slim

WORKDIR /app

# copiar arquivos de dependência
COPY pyproject.toml uv.lock ./

# instalar uv
RUN pip install uv

# instalar dependências
RUN uv sync

# copiar código
COPY . .

EXPOSE 8080

CMD ["uv", "run", "fastapi", "run", "agente_marketing.py", "--host", "0.0.0.0", "--port", "8080"]