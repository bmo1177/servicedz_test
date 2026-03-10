import time
from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient

class SearchPerformanceTests(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_services_search_performance(self):
        """
        Teste si la recherche de services repond en moins de 500ms
        """
        start_time = time.time()
        response = self.client.get('/api/search/services/?q=plombier')
        duration = time.time() - start_time
        
        self.assertEqual(response.status_code, 200)
        self.assertLess(duration, 0.5, f"La requete a pris {duration}s, superieur a 500ms")

    def test_autocomplete_performance(self):
        """
        Teste si l'autocompletion repond en moins de 200ms
        """
        start_time = time.time()
        response = self.client.get('/api/search/autocomplete/?q=plo')
        duration = time.time() - start_time
        
        self.assertEqual(response.status_code, 200)
        self.assertLess(duration, 0.2, f"La requete a pris {duration}s, superieur a 200ms")
