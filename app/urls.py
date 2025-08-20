from .views import *
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'directors',DirectorsView) #define as urls do post
router.register(r'movies',MoviesView)
router.register(r'plans',PlansView)
router.register(r'favorites',FavoriteMoviesView)

urlpatterns = router.urls

