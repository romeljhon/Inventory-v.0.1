from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BusinessViewSet, BranchViewSet, CategoryViewSet, ItemViewSet, InventoryHistoryViewSet

router = DefaultRouter()
router.register(r'business', BusinessViewSet)
router.register(r'branch', BranchViewSet)
router.register(r'category', CategoryViewSet)
router.register(r'item', ItemViewSet)
router.register(r'inventory-history', InventoryHistoryViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
