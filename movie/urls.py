from django.urls import include, path
# from movie.views import ActorAPIView, MovieAPIView
# from movie.serializers import MovieActorSerializer
from movie.views import ActorViewSet, CommentAPIView, MovieActorAPIView, MovieViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('movies', MovieViewSet, basename='movie')
router.register('actors', ActorViewSet)

urlpatterns = [
    path('comments/', CommentAPIView.as_view()),
    path('', include(router.urls)),
    path('movies/<int:id>/actors', MovieActorAPIView.as_view())
]
