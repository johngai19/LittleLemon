from django.test import TestCase
from LittleLemonAPI.models import MenuItem
from LittleLemonAPI.serializers import MenuItemSerializer


class MenuViewTest(TestCase):
    def setUp(self):
        self.item1 = MenuItem.objects.create(title="IceCream", price=80, inventory=100)
        self.item2 = MenuItem.objects.create(title="LemonCake", price=120, inventory=50)
        self.item3 = MenuItem.objects.create(title="MintLemonade", price=90, inventory=75)

    def test_getall(self):
        items = MenuItem.objects.all()
        serializer = MenuItemSerializer(items, many=True)
        self.assertEqual(serializer.data, [
            {'id': self.item1.id, 'title': 'IceCream', 'price': '80.00', 'inventory': 100},
            {'id': self.item2.id, 'title': 'LemonCake', 'price': '120.00', 'inventory': 50},
            {'id': self.item3.id, 'title': 'MintLemonade', 'price': '90.00', 'inventory': 75},
        ])
