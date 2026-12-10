from datetime import date

from rest_framework import serializers
from movie.models import Actor, Comment, Movie


class MovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = '__all__'


class ActorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = ('id', 'name', 'gender')

    def validate_birthdate(self, value):
        today = date.today()
        min_date = date(1950, 1, 1)

        if value < min_date or value > today:
            return serializers.ValidationError('Invalid birthday. Enter a date between January 1, 1950, and today')
        return value


class MovieActorSerializer(serializers.Serializer):
    actor_id = serializers.PrimaryKeyRelatedField(queryset=Actor.objects.all(), source='actor')


class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ('id', 'movie', 'user', 'text', 'created_at')
        read_only_fields = ['user']
