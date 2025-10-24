from rest_framework.test import APITestCase
from django.urls import reverse
from rest_framework import status

from app.models import Dish, Restaurant, Menu
from app.serializers import DishSerializer


class DishApiTestCase(APITestCase):
    def test_get(self):
        restaurant = Restaurant.objects.create(
            name='Test Restoran',
            description='Sinov uchun',
            address='Farg‘ona',
            phone='+998901112233'
        )

        menu = Menu.objects.create(
            restaurant=restaurant,
            title='Milliy taomlar',
            description='Mazali taomlar'
        )
        dish1 = Dish.objects.create(name='Oshxona', price=15000, restaurant=restaurant, menu=menu)
        dish2 = Dish.objects.create(name='Shorvaxona', price=35000, restaurant=restaurant, menu=menu)
        dish3 = Dish.objects.create(name='Mastavaxona', price=5000, restaurant=restaurant, menu=menu)

        url = reverse('dish-list')

        serializer = DishSerializer([dish1, dish2, dish3], many=True)
        # print(serializer.data)

        response = self.client.get(url)
        # print(response.status_code, response.data)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(serializer.data, response.data)

