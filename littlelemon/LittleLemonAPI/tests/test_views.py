from django.test import TestCase
from LittleLemonAPI.models import MenuItem
from LittleLemonAPI.serializers import MenuItemSerializer


class MenuViewTest(TestCase):
    def setUp(self):
        MenuItem.objects.create(title="IceCream", price=80, inventory=100)
        MenuItem.objects.create(title="LemonCake", price=120, inventory=50)
        MenuItem.objects.create(title="MintLemonade", price=90, inventory=75)

    def test_getall(self):
        items = MenuItem.objects.all()
        serializer = MenuItemSerializer(items, many=True)
        self.assertEqual(serializer.data, [
            {'id': 1, 'title': 'IceCream', 'price': '80.00', 'inventory': 100},
            {'id': 2, 'title': 'LemonCake', 'price': '120.00', 'inventory': 50},
            {'id': 3, 'title': 'MintLemonade', 'price': '90.00', 'inventory': 75},
        ])
