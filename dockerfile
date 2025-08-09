FROM python:3.11-slim

# Sett arbeidsmappe i containeren
WORKDIR /app

# Kopier krav-fil og installer avhengigheter
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Kopier resten av koden
COPY . .

# Eksponer port 5000
EXPOSE 5000

# Kjør appen
CMD ["python", "app.py"]
