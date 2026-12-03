from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User


class Transacao(models.Model):
    TIPO_CHOICES = [
        ('RECEITA', 'Receita'),
        ('DESPESA', 'Despesa'),
    ]

    descricao = models.CharField(max_length=100)
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    tipo = models.CharField(max_length=7, choices=TIPO_CHOICES)
    data = models.DateField(default=timezone.now)
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    criado_em = models.DateTimeField(auto_now_add=True, null=True, blank=True)

    def _str_(self):
        return f"{self.descricao} - R${self.valor}"

class LogTransacao(models.Model):
    ACAO_CHOICES = [
        ('CRIOU', 'Criou'),
        ('EDITOU', 'Editou'),
        ('EXCLUIU', 'Excluiu'),
    ]

    usuario = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    acao = models.CharField(max_length=10, choices=ACAO_CHOICES)
    descricao = models.CharField(max_length=100)
    valor = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    tipo = models.CharField(max_length=7, blank=True)
    data_transacao = models.DateField(null=True, blank=True)
    data_hora = models.DateTimeField(auto_now_add=True)
    detalhes = models.TextField(blank=True)

    def _str_(self):
        return f"{self.data_hora} - {self.usuario} - {self.acao} - {self.descricao}"

        
        
class Agendamento(models.Model):
    TIPO_CHOICES = [
        ('receita', 'Receita'),
        ('despesa', 'Despesa'),
    ]

    descricao = models.CharField(max_length=100)
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    tipo = models.CharField(max_length=10, choices=TIPO_CHOICES)
    data_agendada = models.DateField()
    efetivado = models.BooleanField(default=False)
    criado_em = models.DateTimeField(auto_now_add=True)

    def _str_(self):
        return f"{self.descricao} - {self.data_agendada}"

class Meta(models.Model):
    descricao = models.CharField(max_length=100)
    valor_objetivo = models.DecimalField(max_digits=10, decimal_places=2)
    valor_atual = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    data_limite = models.DateField(null=True, blank=True)
    criada_em = models.DateTimeField(auto_now_add=True)

    def _str_(self):
        return f"{self.descricao} - R$ {self.valor_atual} / R$ {self.valor_objetivo}"

    def progresso(self):
        if self.valor_objetivo and self.valor_objetivo > 0:
            valor = int((self.valor_atual / self.valor_objetivo) * 100)
            if valor > 100:
                valor = 100
            return valor
        return 0
