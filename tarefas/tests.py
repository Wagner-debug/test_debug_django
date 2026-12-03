import json

from django.test import TestCase
from django.urls import reverse

from .models import Categoria, Tarefa


class TarefaTestCase(TestCase):
    def setUp(self):
        self.categoria = Categoria.objects.create(nome="Categoria Teste")
        self.tarefa = Tarefa.objects.create(
            titulo="Estudar testes no Django",
            categoria=self.categoria,
            concluida=False,
        )

    def test_criacao_tarefa(self):
        self.assertEqual(self.tarefa.titulo, "Estudar testes no Django")

    def test_listar_tarefas(self):
        response = self.client.get(reverse("listar_tarefas"))

        self.assertEqual(response.status_code, 200)
        self.assertJSONEqual(
            response.content,
            {
                "tarefas": [
                    {
                        "id": self.tarefa.id,
                        "titulo": self.tarefa.titulo,
                        "concluida": self.tarefa.concluida,
                    }
                ]
            },
        )

    def test_criar_tarefa(self):
        payload = {
            "titulo": "Nova tarefa",
            "categoria_id": self.categoria.id,
        }

        response = self.client.post(
            reverse("criar_tarefa"),
            data=json.dumps(payload),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 200)
        tarefa = Tarefa.objects.get(titulo="Nova tarefa")
        self.assertJSONEqual(
            response.content,
            {
                "tarefas": [
                    {
                        "id": tarefa.id,
                        "titulo": tarefa.titulo,
                        "concluida": False,
                        "categoria": self.categoria.id,
                    }
                ]
            },
        )
