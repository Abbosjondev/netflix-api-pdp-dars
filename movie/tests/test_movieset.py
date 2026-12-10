from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from movie.models import Movie, Actor

class TestMovieViewSet(APITestCase):
    def setUp(self) -> None:
        movies_data = [
            {"name": "Movie 1", "year": 2001, "imdb": 7.6, "genre": "Action"},
            {"name": "Movie 2", "year": 1981, "imdb": 8.1, "genre": "Horror"},
            {"name": "Movie last", "year": 2026, "imdb": 4.4, "genre": "Drama"}
        ]
        self.movies = Movie.objects.bulk_create([Movie(**m) for m in movies_data])
        self.movie = self.movies[0]

        self.actor = Actor.objects.create(name="Keanu Reeves")

        self.list_url = reverse('movie-list')
        self.detail_url = reverse('movie-detail', kwargs={'pk': self.movie.pk})


    def test_get_movies_list(self):
        response = self.client.get(self.list_url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.json()), 3)

    def test_create_movie(self):
        data = {"name": "Inception", "year": 2010, "imdb": 8.8, "genre": "Sci-Fi"}
        response = self.client.post(self.list_url, data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Movie.objects.count(), 4)
        self.assertEqual(response.json()['name'], "Inception")

    def test_retrieve_single_movie(self):
        response = self.client.get(self.detail_url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.json()['name'], self.movie.name)

    def test_update_movie(self):
        data = {"name": "Movie 1 Updated", "year": 2002, "imdb": 8.0, "genre": "Action"}
        response = self.client.put(self.detail_url, data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.movie.refresh_from_db()
        self.assertEqual(self.movie.name, "Movie 1 Updated")

    def test_delete_movie(self):
        response = self.client.delete(self.detail_url)
        
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Movie.objects.count(), 2)


    def test_filter_by_genre(self):
        response = self.client.get(self.list_url, {'genre': 'Action'})
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.json()), 1)
        self.assertEqual(response.json()[0]['genre'], 'Action')

    def test_search_movie(self):
        response = self.client.get(self.list_url, {'search': 'last'})
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.json()), 1)
        self.assertEqual(response.json()[0]['name'], 'Movie last')

    def test_ordering_by_imdb(self):
        response = self.client.get(self.list_url, {'ordering': '-imdb'})
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        imdb_scores = [item['imdb'] for item in response.json()]
        self.assertEqual(imdb_scores, ['8.1', '7.6', '4.4'])

    def test_add_actor_to_movie(self):
        url = reverse('movie-add-actor', kwargs={'pk': self.movie.pk})
        response = self.client.post(url, {'actor_id': self.actor.pk}, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.json()['status'], f"{self.actor.name} added successfully")
        self.assertTrue(self.movie.actors.filter(pk=self.actor.pk).exists())

    def test_remove_actor_from_movie(self):        
        url = reverse('movie-remove-actor', kwargs={'pk': self.movie.pk})
        response = self.client.delete(url, {'actor_id': self.actor.pk}, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.json()['status'], f"{self.actor.name} removed successfully")
        self.assertFalse(self.movie.actors.filter(pk=self.actor.pk).exists())

    def test_add_nonexistent_actor_fails(self):
        url = reverse('movie-add-actor', kwargs={'pk': self.movie.pk})
        response = self.client.post(url, {'actor': 9999}, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)