from rest_framework import generics
from rest_framework.response import Response
from .models import Blog , comment
from .serializers import BlogSerializer , CommentSerializer
from .paginations import CustomPagination
from rest_framework import filters
# Create your views here. for blog app get and post method for blog and comment model
class BlogAPIView(generics.ListCreateAPIView):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer
    pagination_class = CustomPagination
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['blog_title', 'blog_body']
    ordering_fields = ['id']

# Create your views here. for blog app get and post method for blog and comment model
class CommentAPIView(generics.ListCreateAPIView):
    queryset = comment.objects.all()
    serializer_class = CommentSerializer
    pagination_class = CustomPagination

# Detail view for blog app get, put and delete method for blog model
class BlogDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer

# Detail view for blog app get, put and delete method for comment model
class CommentDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = comment.objects.all()
    serializer_class = CommentSerializer

