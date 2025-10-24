from rest_framework import serializers
from .models import Restaurant, Menu, Dish, Customer, Order, Driver, Like, Comment


class RestaurantSerializer(serializers.ModelSerializer):
    class Meta:
        model = Restaurant
        fields = '__all__'


class MenuSerializer(serializers.ModelSerializer):
    class Meta:
        model = Menu
        fields = ['name']


class CommentSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Comment
        fields = ['id', 'user', 'text', 'created']


class LikeSerializer(serializers.ModelSerializer):
    user = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Like
        fields = ['id', 'user', 'like']


class DishSerializer(serializers.ModelSerializer):
    menu = serializers.PrimaryKeyRelatedField(read_only=True)
    likes_count = serializers.SerializerMethodField()
    dislikes_count = serializers.SerializerMethodField()
    comments_count = serializers.SerializerMethodField()
    comments = CommentSerializer(many=True, read_only=True)

    class Meta:
        model = Dish
        fields = ['id', 'name', 'price', 'menu', 'likes_count', 'dislikes_count', 'comments_count', 'comments']
        depth = 1

    def get_likes_count(self, instance):
        return instance.likes.filter(like=True).count()

    def get_dislikes_count(self, instance):
        return instance.likes.filter(like=False).count()

    def get_comments_count(self, instance):
        return instance.comments.count()




class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = ['username', 'phone', 'restaurant']
        read_only_fields = ['restaurant']


class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = '__all__'


class DriverSerializer(serializers.ModelSerializer):
    class Meta:
        model = Driver
        fields = '__all__'
