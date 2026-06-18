from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView

urlpatterns = [
    # Django's built-in admin panel
    path('admin/', admin.site.urls),

    # All our blog API endpoints (defined in posts/urls.py)
    path('api/', include('posts.urls')),

    # drf-spectacular: generates the raw OpenAPI schema (JSON)
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),

    # Swagger UI — visit http://localhost:8000/swagger/ to test the API interactively
    path('swagger/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),

    # ReDoc — another style of API documentation
    path('redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
]
