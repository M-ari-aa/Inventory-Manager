import json

from django.test import TestCase, Client
from inventory.models import InventoryItem

class InventoryAPITests(TestCase):

    def setUp(self):
        self.client = Client()
        self.url = '/api/items/'

    def test_valid_item_creation(self):

        response = self.client.post(
            self.url,
            data=json.dumps({
                'name': 'Keyboard',
                'quantity': 10
            }),
            content_type='application/json'
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(InventoryItem.objects.count(), 1)


    def test_empty_item_name(self):

        response = self.client.post(
            self.url,
            data=json.dumps({
                'name': '   ',
                'quantity': 10
            }),
            content_type='application/json'
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(InventoryItem.objects.count(), 0)

    def test_zero_quantity(self):

        response = self.client.post(
            self.url,
            data=json.dumps({
                'name': 'Mouse',
                'quantity': 0
            }),
            content_type='application/json'
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(InventoryItem.objects.count(), 0)

    def test_negative_quantity(self):

        response = self.client.post(
            self.url,
            data=json.dumps({
                'name': 'Monitor',
                'quantity': -5
            }),
            content_type='application/json'
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(InventoryItem.objects.count(), 0)