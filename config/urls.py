from django.contrib import admin
from rest_framework.permissions import AllowAny
from drf_yasg import openapi 
from drf_yasg.views import get_schema_view
from django.urls import include, path
from rest_framework.authtoken.views import obtain_auth_token

schema_view = get_schema_view(
    openapi.Info(
        title="API Documentation NEW",
        default_version='v1.1',
    ),
    public=True,
    permission_classes=(AllowAny,),
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', obtain_auth_token),
    path('swagger-ui/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
    path('', include('movie.urls')),
]
