from .models import *
from .serializers import *
from rest_framework.viewsets import ModelViewSet

class DirectorsView(ModelViewSet):
    queryset = Directors.objects.all() #consulta do banco de dados (select * from directors)
    serializer_class = DirectorsSerializer

class MoviesView(ModelViewSet):
    queryset = Movies.objects.all() #consulta no banco de dados
    serializer_class = MoviesSerializer #converte python p jspo

class PlansView(ModelViewSet):
    queryset = Plans.objects.all()
    serializer_class = PlansSerializer

class FavoriteMoviesView(ModelViewSet):
    queryset = FavoriteMovies.objects.all()
    serializer_class = FavoriteMoviesSerializer