FROM python:3.11-slim

# Ishchi katalog
WORKDIR /app

# Python keshini o'chirish va loglarni to'g'ridan-to'g'ri terminalga chiqarish
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Bog'liqliklarni o'rnatish
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Loyiha kodlarini nusxalash
COPY . .

# Botni ishga tushirish
CMD ["python", "bot.py"]
