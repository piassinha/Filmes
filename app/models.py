from django.db import models
from .user_manager import CustomUserManager
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin

class Customuser(AbstractBaseUser, PermissionsMixin):
    name = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    cpf = models.CharField(max_length=12, unique=True)
    phone_number = models.CharField(max_length=15, null=True, blank= True, unique=True)
    birth_date = models.DateField(null=True, blank=True)

    is_staff = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["cpf"]

#usa o gerenciador criado:
    objects = CustomUserManager()

    def __str__(self):
        return self.name

CATEGORIES =  [ 
    ('Terror', 'Terror'),
    ('Comédia', 'Comédia'),
    ('Ação', 'Ação'),
    ('Romance', 'Romance'),
    ('Ficção', 'Ficção'),
    ('Documentário', 'Documentário'),
    ('Drama', 'Drama'),
] #aq vc cria uma lista c as categorias q sera adicionada dps em choices, escreve duas vezes pq uma vc fala como fica o nome no codigo e outra como fica no visual

class Directors(models.Model):
   name = models.CharField(max_length=400,null=False,blank=False)   #aqui vc vai poder inserir o nome dos diretores
   
#quando imprimir a classe essa variável vai deixar no nosso sistema o nome dos planos(qnd mudamos direto no localhost), aq colocamos self.name p deixar no titulo o nome do diretor.
   def __str__(self):
        return self.name

class Movies(models.Model):
    title = models.CharField(max_length=400,null=False, blank=False) #insere titulo , insere caracteres e n pode ser nulo nem em branco
    description = models.CharField(max_length=1000,null=False, blank=False) #insere a descriçao, insere caracteres e n pode ser nulo nem em branco
    category = models.CharField(max_length=50,choices=CATEGORIES, null=False) #aq vc vai adicionar as categorias q foram colocadas ali em cima em CATEGORIES
    published_date = models.DateField()  #aq vc vai adicionar a data de publicação, fica em modelo de data tipo 00/00/00
    photo = models.CharField(max_length=1000,null=False,blank=False) #aq vc vai adicionar a foto, cm bastante caracteres p link da foto ser adicionado
    directors = models.ManyToManyField(Directors) #aq vc adiciona o nome do diretor porem ele faz um link com o class director em (directors) e manytomany vc diz q pode adicionar varios diretores
    classification = models.IntegerField(null=True)

    #quando imprimir a classe essa variável vai deixar no nosso sistema o nome dos planos(qnd mudamos direto no localhost), aqui colocamos self.title p deixar o titulo do filme em destaque:
    def __str__(self):
        return self.title

#cria meio que a parte da planilha com os "Planos" do nosso streaming
class Plans(models.Model):
    name = models.CharField(max_length=200,null=False,blank=False) #aq vc adiciona o nome do plano, max lenght e quantidade de caracteres e n permite deixar nulo ou em branco
    price = models.DecimalField(max_digits=6,decimal_places=2) #aq vc adiciona p inserir o preço e maximo de digitos, e casas decimais

    #quando imprimir a classe essa variável vai deixar no nosso sistema o nome dos planos(qnd mudamos direto no localhost), aq colocamos self.name p deixar no titulo o nome do plano.
    def __str__(self):
        return self.name

class FavoriteMovies(models.Model):
   movie_FK = models.ForeignKey(Movies, related_name="FavoriteMovies_movie_FK", on_delete=models.CASCADE)
   user_FK = models.ForeignKey(Customuser, related_name="FavoriteMovies_user_FK", on_delete=models.CASCADE)
   
   def __str__(self):
      return self.movie_FK.title
