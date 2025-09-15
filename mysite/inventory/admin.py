from django.contrib import admin
from .models import Business, Branch, Category, Item, InventoryHistory

admin.site.register(Business)
admin.site.register(Branch)
admin.site.register(Category)
admin.site.register(Item)
admin.site.register(InventoryHistory)
