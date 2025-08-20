# 1. Imagem Base: Começamos com uma imagem oficial do Python.
FROM python:3.11-slim

# 2. Variáveis de Ambiente: Melhora a saída de logs do Python no Docker.
ENV PYTHONUNBUFFERED 1

# 3. Diretório de Trabalho: Define a pasta principal dentro da caixa.
WORKDIR /app

# 4. Copia e Instala as Dependências:
# Copia primeiro o arquivo de requisitos para aproveitar o cache do Docker.
COPY requirements.txt .
RUN pip install -r requirements.txt

# 5. Copia o Resto do Projeto: Agora, copia todo o seu código para dentro da caixa.
COPY . .