# CacheSheild
A small Flask service that sits in front of a third-party weather API (Open-Meteo) and caches responses in Redis. Redis runs in Docker. I load-tested the service with k6 before and after adding the cache to measure the difference.
