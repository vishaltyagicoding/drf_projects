from django.urls import path
from . import views

urlpatterns = [
    path('blogs/', views.BlogAPIView.as_view(), name='blog-list'),
    path('blogs/<int:pk>/', views.BlogDetailAPIView.as_view(), name='blog-detail'),
    path('comments/', views.CommentAPIView.as_view(), name='comment-list'),
    path('comments/<int:pk>/', views.CommentDetailAPIView.as_view(), name='comment-detail'),

]