from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from rest_framework.viewsets import ModelViewSet
from rest_framework.response import Response
from rest_framework.generics import ListAPIView
from rest_framework.decorators import action
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend
from movie.models import Actor, Comment, Movie
from movie.serializers import ActorSerializer, CommentSerializer, MovieActorSerializer, MovieSerializer
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly
from rest_framework.authentication import TokenAuthentication

# class MovieAPIView(APIView):
#     def get(self, request):
#         movies = Movie.objects.all()
#         serializer = MovieSerializer(movies, many=True)
#         return Response(data=serializer.data)

# class ActorAPIView(APIView):
#     def get(self, request):
#         actors = Actor.objects.all()
#         serializer = ActorSerializer(actors, many=True)
#         return Response(data=serializer.data)

class MovieViewSet(ModelViewSet):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer

    filter_backends = DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter
    search_fields = "name", "genre"

    filterset_fields = "genre",
    ordering_fields = "imdb",

    def _get_movie_and_actor(self, request) -> tuple[Movie, Actor]:
        movie = self.get_object()
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        actor = serializer.validated_data['actor']
        return movie, actor

    @action(detail=True, methods=['POST'], url_path='add-actor', serializer_class=MovieActorSerializer)
    def add_actor(self, request, pk=None):
        movie, actor = self._get_movie_and_actor(request)
        movie.actors.add(actor) # type: ignore
        return Response({'status': f"{actor.name} added successfully"})


    @action(detail=True, methods=['DELETE'], url_path='remove-actor', serializer_class=MovieActorSerializer)
    def remove_actor(self, request, pk=None):
        movie, actor = self._get_movie_and_actor(request)
        movie.actors.remove(actor) # type: ignore
        return Response({'status': f"{actor.name} removed successfully"}) 


class ActorViewSet(ModelViewSet):
    queryset = Actor.objects.all()
    serializer_class = ActorSerializer

class MovieActorAPIView(ListAPIView):
    serializer_class = ActorSerializer

    def get_queryset(self):
        movie_id = self.kwargs['id']
        movie = get_object_or_404(Movie, pk=movie_id)
        return movie.actors.all() # type: ignore

class CommentAPIView(APIView):
    authentication_classes = [TokenAuthentication]  # noqa: RUF012
    permission_classes = [IsAuthenticated]  # noqa: RUF012

    def get(self, request):
        comments = Comment.objects.all()
        serializer = CommentSerializer(comments, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = CommentSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(user=request.user)
        return Response(serializer.data, status=201)

    def delete(self, request):
        comment_id = request.data.get('id')
        comment = get_object_or_404(Comment, pk=comment_id, user=request.user)
        comment.delete()
        return Response(status=204)