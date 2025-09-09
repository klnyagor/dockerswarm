FROM python:3.11-slim

# Define diretório de trabalho
WORKDIR /app

# Instala dependências do sistema (psycopg2 precisa de gcc e libpq)
RUN apt-get update && apt-get install -y \
    gcc libpq-dev && rm -rf /var/lib/apt/lists/*

# Copia dependências Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia código
COPY . .

# Expõe porta do Flask
EXPOSE 5000

# Comando de execução
CMD ["flask", "--app", "app.py", "run", "--host=0.0.0.0", "--port=5000"]





# # Usar imagem oficial Python
# FROM python:3.11-slim

# # Definir diretório de trabalho
# WORKDIR /app

# # Copiar requirements e instalar dependências
# COPY requirements.txt .
# RUN pip install --no-cache-dir -r requirements.txt

# # Copiar todo o código
# COPY . .

# # Variável de ambiente para Flask
# ENV FLASK_APP=app.py
# ENV FLASK_RUN_HOST=0.0.0.0
# ENV FLASK_RUN_PORT=5000

# ENV POSTGRES_USER=postgres
# ENV POSTGRES_PASSWORD=123456
# ENV POSTGRES_DB=db_seupet
# ENV POSTGRES_HOST=db
# ENV POSTGRES_PORT=5432

# # Expor porta
# EXPOSE 5000

# # Rodar aplicação
# CMD ["flask", "run"]
