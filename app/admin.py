from django.contrib import admin
from .models import *
from django.contrib.auth.admin import UserAdmin

class CustomUserAdmin(UserAdmin):
    model = Customuser
    list_display = ['id', 'email', 'cpf']
    search_fields = ['email', 'cpf']
    ordering = ['email']

class MovieAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'description') #aq vc lista quais categorias vao aparecer no seu filme na tela
    search_fields = ('title', 'category') #cria um campo de busca

admin.site.register(Directors)
admin.site.register(Movies,MovieAdmin)
admin.site.register(Plans)
admin.site.register(FavoriteMovies)
