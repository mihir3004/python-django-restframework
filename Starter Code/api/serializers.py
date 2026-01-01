from django.utils.timezone import now
from rest_framework import serializers

from .models import OrderItem, Order, Product, User


class UserSerializer(serializers.ModelSerializer):
    day_since = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ('username','email','day_since')

    def get_day_since(self,obj):
        return (now() - obj.date_joined).seconds

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ('name','description','stock','price')
    def validate_price(self,value):
        if value <= 0 :
            raise serializers.ValidationError('Price must be greater than 0')
        return value

class OrderItemSerializer(serializers.ModelSerializer):
    # product = ProductSerializer(read_only=True)
    product_name = serializers.CharField(source='product.name',read_only=True)
    class Meta:
        model = OrderItem
        fields=('product_name','quantity')

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True,read_only=True)
    user= UserSerializer(read_only=True)
    class Meta:
        model = Order
        fields = ('order_id','user','created_at','status','items')

class ProductInfoSerializer(serializers.Serializer):
    products = ProductSerializer(many=True)
    count = serializers.IntegerField()
    max_price = serializers.FloatField()

