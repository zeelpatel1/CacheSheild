# CacheShield
 
A small Flask service that sits in front of a third-party weather API (Open-Meteo) and caches responses in Redis. Redis runs in Docker. I load-tested the service with k6 before and after adding the cache to measure the difference.

## Problem statement
 
Reduce response latency and upstream API usage without changing anything for the client.
 
## Architecture
 
```
Client -> [Flask app] -> [Redis cache (Docker)]
               |
               +-- only on cache miss --> Open-Meteo API
```

## How to run
 
**Prerequisites:** Python 3.10+, Docker Desktop, k6
 
```bash
# 1. Start Redis
docker run -d --name cacheshield-redis -p 6379:6379 redis:7
 
# 2. Create a virtual environment and install dependencies
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Mac/Linux
pip install -r requirements.txt
 
# 3. Run the app
python app.py
```

## Load test
 
Run the app with `debug=False`, then:
 
```bash
k6 run loadtest/baseline.js
```
 
The test uses 10 virtual users for 30 seconds against the same location. I ran the identical script against the app without Redis and with Redis.
 
## Results
 
| Metric | Without Redis | With Redis | Improvement |
|---|---|---|---|
| p95 latency | 1.38 s | 48.96 ms | 96.5% lower |
| Average latency | 1.22 s | 39.34 ms | 96.8% lower |
| Requests per second | 8.05 | 243.5 | about 30x |
| Total requests in 30 s | 246 | 7,313 | about 30x |
| Failed requests | 0% | 0% | no change |
