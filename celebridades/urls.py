from django.urls import path
from . import views #

app_name= 'celebridades'

urlpatterns = [
    path('lista/', views.lista_view, name='lista'),
    path('confirmar_presenca/', views.confirmar_presenca, name='confirmar'),
    path('look_detalhe/', views.look_detalhe, name='detalhe'),
]
