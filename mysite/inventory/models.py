from django.db import models

class Business(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name

class Branch(models.Model):
    business = models.ForeignKey(Business, on_delete=models.CASCADE, related_name='branches')
    name = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.name} ({self.business.name})"

class Category(models.Model):
    name = models.CharField(max_length=255)
    color = models.CharField(max_length=255) # HSL color code

    def __str__(self):
        return self.name

class Item(models.Model):
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, related_name='items')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, related_name='items')
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    quantity = models.IntegerField()
    value = models.DecimalField(max_digits=10, decimal_places=2)
    createdAt = models.DateTimeField(auto_now_add=True)
    unitType = models.CharField(max_length=50, blank=True)
    expirationDate = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.name

class InventoryHistory(models.Model):
    item = models.ForeignKey(Item, on_delete=models.CASCADE, related_name='history')
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, related_name='inventory_history')
    change = models.IntegerField()
    newQuantity = models.IntegerField()
    type = models.CharField(max_length=50) # 'add', 'update', 'quantity'
    createdAt = models.DateTimeField(auto_now_add=True)
    itemName = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.itemName} ({self.type}: {self.change})"
