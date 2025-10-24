from rest_framework.routers import DefaultRouter
from .views import RestaurantViewSet, DishViewSet

router = DefaultRouter()
router.register(r'restaurant', RestaurantViewSet)

router.register(r'dish', DishViewSet)
urlpatterns = router.urls
