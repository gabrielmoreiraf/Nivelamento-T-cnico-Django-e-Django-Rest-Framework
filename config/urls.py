
from django.contrib import admin
from django.urls import path
from tasks.views import TaskViewSet

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/tasks/', TaskViewSet.as_view({'get': 'list', 'post': 'create'}), name='task-list'),
    path('api/tasks/<int:pk>/', TaskViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'}), name='task-detail'),
]