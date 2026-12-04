import json
from flask import Flask, request, jsonify
import requests
import redis

app = Flask(__name__)

URL = "https://api.open-meteo.com/v1/forecast"
CACHE_TTL = 60

r = redis.Redis(host="localhost", port=6379, decode_responses=True)

@app.route('/')
def hello():
    return 'CacheShield is running'

@app.route('/weather')
def weather():
    lat = request.args.get("lat", "19.07")
    lon = request.args.get("lon", "72.88")

    key = f"weather:{lat}:{lon}"

    # 1. Look in Redis first
    cache = r.get(key)
    if cache:
        data = json.loads(cache)
        data["source"] = "cache"
        return jsonify(data)

    # 2. Cache miss: call the upstream API
    params = {
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m,relative_humidity_2m"
    }
    res = requests.get(URL, params=params, timeout=5)
    data = res.json()                              # create data first

    # 3. Save to Redis, then respond
    r.set(key, json.dumps(data), ex=CACHE_TTL)     # now data exists

    data["source"] = "upstream"
    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=False)