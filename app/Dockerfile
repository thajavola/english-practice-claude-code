FROM python:3.13-slim
WORKDIR /app
RUN pip install --no-cache-dir "psycopg[binary]==3.2.*"
COPY serveur.py importer.py ./
COPY static ./static
EXPOSE 8080
CMD ["python", "-u", "serveur.py"]
