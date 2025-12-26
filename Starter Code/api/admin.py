from django.contrib import admin
from . models import Order,Product,OrderItem
# Register your models here.


class ProductClassAdmin(admin.ModelAdmin):
    list_display = ('name','price','description')

class OrderItemClassAdmin(admin.ModelAdmin):
    list_display = ('order','product','quantity')

class OrderClassAdmin(admin.ModelAdmin):
    list_display = ('order_id','user_name','created_at','status')

    def user_name(self,obj):
        return obj.user.username
    user_name.short_description = 'User Name'

admin.site.register(Product,ProductClassAdmin)
admin.site.register(OrderItem,OrderItemClassAdmin)
admin.site.register(Order,OrderClassAdmin)
