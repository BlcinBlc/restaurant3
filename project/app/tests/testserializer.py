from rest_framework.test import APITestCase
from app.models import Dish, Restaurant, Menu
from app.serializers import DishSerializer


class DishSerializerTestCase(APITestCase):
    def test_get(self):
        restaurant = Restaurant.objects.create(
            name='Test Restoran',
            description='Sinov uchun restoran',
            address='Farg‘ona',
            phone='+998901112233'
        )

        menu = Menu.objects.create(
            restaurant=restaurant,
            title='Milliy taomlar',
            description='Mazali taomlar'
        )

        dish1 = Dish.objects.create(name='Matiz', price=3000, restaurant=restaurant, menu=menu)
        dish2 = Dish.objects.create(name='Damas', price=3500, restaurant=restaurant, menu=menu)
        dish3 = Dish.objects.create(name='Tico', price=3010, restaurant=restaurant, menu=menu)

        # data = [
        #     {'id': dish1.id, 'name': 'Matiz', 'price': 3000},
        #     {'id': dish2.id, 'name': 'Damas', 'price': 3500},
        #     {'id': dish3.id, 'name': 'Tico', 'price': 3010},
        # ]

        serializer = DishSerializer([dish1, dish2, dish3], many=True)
        print(serializer.data)
        # self.assertEqual(serializer.data, data)
