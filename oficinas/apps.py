from django.apps import AppConfig
from django.db.models.signals import post_migrate


def dados_de_exemplo(sender, **kwargs):
    """Cria dados de exemplo para a prova (nao faz parte das questoes)."""
    from django.contrib.auth.models import User
    from django.db import DatabaseError

    Categoria = sender.get_model("Categoria")
    Oficina = sender.get_model("Oficina")
    Participante = sender.get_model("Participante")
    if not User.objects.filter(username="aluno").exists():
        User.objects.create_superuser("aluno", "aluno@exemplo.test", "oficina2026")
    if not Categoria.objects.exists():
        p = Categoria.objects.create(nome="Programação")
        r = Categoria.objects.create(nome="Robótica")
        Oficina.objects.create(titulo="Introdução ao Django", categoria=p, data="2027-03-15", local="Lab 1")
        Oficina.objects.create(titulo="Robô seguidor de linha", categoria=r, data="2026-11-20", local="Lab 2")
        Participante.objects.create(nome="Maria da Silva", email="maria@exemplo.test")
        Participante.objects.create(nome="José Souza", email="jose@exemplo.test")
    try:
        Inscricao = sender.get_model("Inscricao")
        campos = {f.name for f in Inscricao._meta.get_fields()}
        if {"participante", "oficina"} <= campos and not Inscricao.objects.exists():
            for p, o in zip(Participante.objects.order_by("nome"), Oficina.objects.order_by("titulo")):
                Inscricao.objects.create(participante=p, oficina=o)
    except (LookupError, DatabaseError):
        pass


class OficinasConfig(AppConfig):
    name = 'oficinas'

    def ready(self):
        post_migrate.connect(dados_de_exemplo, sender=self)
