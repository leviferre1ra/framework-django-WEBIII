from django.shortcuts import render, redirect
from app.models import Desenvolvedor

# Create your views here.

def index(request):
    return render(request, 'index.html')
    
def sobre(request):
    return render(request, 'sobre.html')

def dev(request):
    devs = Desenvolvedor.objects.all().values()
    return render(request, 'desenvolvedores.html', {'desenvolvedores':devs})

def excluirDev(request, id_dev):
    dev = Desenvolvedor.objects.get(id=id_dev)
    dev.delete()
    return redirect('dev')