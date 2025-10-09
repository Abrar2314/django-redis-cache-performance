# Django Redis Cache Performance

This is a Django project demonstrating caching of API responses using Redis. It measures API performance with and without caching.

---

## Features

- Django REST API for managing books
- Redis caching for API responses
- Measure API response time with and without caching
- Prevent duplicate book entries using unique constraints
- Clear Redis cache for testing uncached responses

---

## Prerequisites

Before running this project, make sure you have:

1. **Python 3.12+**
2. **Django**
3. **Redis server**
4. **Requests library** (for Python scripts)
5. **curl** (optional, for testing API from terminal)

# Start Redis server
          redis-server

          
# Testing Performance
# Step 1: Clear Redis cache (for uncached test)
    python manage.py shell -c "from django.core.cache import cache; cache.clear()"

 # Restart server (to make sure new code is loaded):
     python manage.py runserver

# Test again with curl:
   # First request (no cache)
    time curl -s http://127.0.0.1:8000/api/quotes/

  # Second request (cached)
    time curl -s http://127.0.0.1:8000/api/quotes/

You should see first request slower, second request very fast.
