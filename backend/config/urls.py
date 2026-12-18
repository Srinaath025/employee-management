from django.contrib import admin
from django.http import JsonResponse
from django.urls import path, include


def api_root(request):
    return JsonResponse({
        'service': 'Employee Management API',
        'employees': '/api/employees/',
    })


urlpatterns = [
    path('', api_root, name='api_root'),
    path("admin/", admin.site.urls),
    path("api/", include("employees.urls")),
]