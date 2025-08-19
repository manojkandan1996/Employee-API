from rest_framework.routers import DefaultRouter
from .views import DepartmentViewSet, EmployeeViewSet
from django.urls import path, include

router = DefaultRouter()
router.register(r'departments', DepartmentViewSet)
router.register(r'employees', EmployeeViewSet, basename='employee')

urlpatterns = [
    path('', include(router.urls)),
]
