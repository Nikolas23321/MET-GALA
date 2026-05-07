from django.shortcuts import render

# Create your views here.

def lista_view(request):
    return render(request, 'celebridades/lista_view.html')

def confirmar_presenca(request):
    return render(request, 'celebridades/confirmar_presenca.html')

def look_detalhe(request):
    return render(request, 'celebridades/look_detalhe.html')