from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import InscricaoForm
from .models import Categoria, Inscricao, Oficina, Participante


@login_required
def index(request):
    contexto = {
        "total_categorias": Categoria.objects.count(),
        "total_oficinas": Oficina.objects.count(),
        "total_participantes": Participante.objects.count(),
        "total_inscricoes": Inscricao.objects.count(),
    }
    return render(request, "oficinas/index.html", contexto)


@login_required
def nova_inscricao(request):
    # Item 3a - passe os dados enviados para o formulário
    form = InscricaoForm()
    # Item 3b - se o formulário for válido, salve e volte para a listagem



    return render(request, "oficinas/inscricao.html", {"form": form})


# Item 7 - só usuários logados podem ver a listagem

def listagem(request):
    inscricoes = Inscricao.objects.all()
    participante = request.GET.get("participante", "").strip()
    categoria = request.GET.get("categoria", "")
    ano = request.GET.get("ano", "").strip()
    if participante:
        # Item 5a - filtre por parte do nome do participante, sem diferenciar maiúsculas
        pass
    if categoria:
        # Item 5b - filtre por categoria da oficina
        pass
    if ano.isdigit():
        # Item 5c - filtre por ano da data da oficina
        pass
    contexto = {
        "inscricoes": inscricoes,
        "categorias": Categoria.objects.all(),
        "filtro": {"participante": participante, "categoria": categoria, "ano": ano},
    }
    return render(request, "oficinas/listagem_inscricoes.html", contexto)


@login_required
def editar_inscricao(request, pk):
    # A edição não faz parte desta prova
    return redirect("oficinas:listagem")


@login_required
@require_POST
def excluir_inscricao(request, pk):
    # Item 6 - busque a inscrição (ou erro 404) e exclua


    return redirect("oficinas:listagem")
