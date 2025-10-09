# Django Redis Cache Performance

This is a Django project demonstrating caching of API responses using Redis. It measures API performance with and without caching.

---

## Features

- Django REST API for managing books
- Redis caching for API responses
- Measure API response time with and without caching
- Clear Redis cache for testing uncached responses

---

## Prerequisites

Before running this project, make sure you have:

1. **Python 3.12+**
2. **Django**
3. **Redis server**
4. **curl** (for testing API from terminal)

# Start Redis server
          redis-server

          
# Testing Performance
# Step 1: Clear Redis cache (for uncached test)
    python manage.py shell -c "from django.core.cache import cache; cache.clear()"

 # Restart server (to make sure new code is loaded):
     python manage.py runserver

# Test again with curl:
   # First request (no cache)
    time curl -s http://127.0.0.1:8000/api/books/
Expected output example
{"cached":false,"time_taken_seconds":0.0051,"books":[]}
real    0m0.026s
user    0m0.008s
sys     0m0.009s


  # Second request (cached)
    time curl -s http://127.0.0.1:8000/api/books/
Expected output example:
{"cached":true,"time_taken_seconds":0.0012,"books":[]}
real    0m0.014s
user    0m0.006s
sys     0m0.007s

You should see first request slower, second request very fast.
