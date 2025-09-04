FROM python:3.11-slim
WORKDIR /app
COPY . .
RUN pip install requests pytest
CMD ["python", "joke_agent.py"]
# To run tests, use: docker run <image_id> pytest test_joke_agent.py
