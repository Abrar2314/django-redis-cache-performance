from django.core.cache import cache
from django.conf import settings
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Book
from .serializers import BookSerializer
import time

CACHE_TTL = getattr(settings, 'CACHE_TTL', 60*5)

class BookListAPIView(APIView):
    def get(self, request):
        start_time = time.time()

        books = cache.get('all_books')
        if not books:
            queryset = Book.objects.all()
            serializer = BookSerializer(queryset, many=True)
            books = serializer.data
            cache.set('all_books', books, timeout=CACHE_TTL)
            cached = False
        else:
            cached = True

        elapsed_time = time.time() - start_time
        return Response({
            'cached': cached,
            'time_taken_seconds': round(elapsed_time, 5),
            'books': books
        })

    def post(self, request):
        serializer = BookSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            cache.delete('all_books')
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class BookDetailAPIView(APIView):
    def get(self, request, pk):
        start_time = time.time()

        book = cache.get(f'book_{pk}')
        if not book:
            try:
                obj = Book.objects.get(pk=pk)
            except Book.DoesNotExist:
                return Response({'error': 'Book not found'}, status=status.HTTP_404_NOT_FOUND)
            serializer = BookSerializer(obj)
            book = serializer.data
            cache.set(f'book_{pk}', book, timeout=CACHE_TTL)
            cached = False
        else:
            cached = True

        elapsed_time = time.time() - start_time
        return Response({
            'cached': cached,
            'time_taken_seconds': round(elapsed_time, 5),
            'book': book
        })
