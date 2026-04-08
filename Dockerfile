# 1. Use the official Python image
FROM python:3.10-slim

# 2. Set the folder inside the container
WORKDIR /app

# 3. Copy your list of tools and install them
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copy EVERYTHING from your main folder to the container
COPY . .

# 5. THE FIX: Run app.py directly from the main folder
CMD ["python", "app.py"]
