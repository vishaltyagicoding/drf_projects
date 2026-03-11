from django.urls import path, include
from . import views


from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('employees', views.EmployeeViewSet, basename='employee')



urlpatterns = [
    # path('', views.EmployeeListView.as_view(), name='employee-list'), 
    # path('<int:pk>/', views.EmployeeDetailView.as_view(), name='employee-detail'),
    path('', include(router.urls)),
]
