from django.urls import path
from . import views
from .views import listar_agendamentos, criar_agendamento, efetivar_agendamento, editar_agendamento, excluir_agendamento, saldo_page
from .views import listar_metas, criar_metas, editar_metas, excluir_metas, adicionar_valor_metas

urlpatterns = [
    path('', views.home, name='home'),
    path('saldo/', views.saldo, name='listar_saldo'),
    path('transacoes/', views.listar_transacoes, name='listar_transacoes'),
    path('transacoes/nova/', views.nova_transacao, name='nova_transacao'),
    path('transacoes/<int:pk>/editar/', views.editar_transacao, name='editar_transacao'),
    path('transacoes/<int:pk>/excluir/', views.excluir_transacao, name='excluir_transacao'),
    path('log/', views.listar_log, name='listar_log'),
    path('agendamentos/', listar_agendamentos, name='listar_agendamentos'),
    path('agendamentos/novo/', criar_agendamento, name='criar_agendamento'),
    path('agendamentos/<int:pk>/efetivar/', efetivar_agendamento, name='efetivar_agendamento'),
    path('agendamentos/<int:pk>/editar/', editar_agendamento, name='editar_agendamento'),
    path('agendamentos/<int:pk>/excluir/', excluir_agendamento, name='excluir_agendamento'),
    path('meu-saldo/', saldo_page, name='saldo_page'),
    path('metas/', listar_metas, name='listar_metas'),
    path('metas/novo/', criar_metas, name='criar_metas'),
    path('metas/<int:pk>/editar/', editar_metas, name='editar_metas'),
    path('metas/<int:pk>/excluir/', excluir_metas, name='excluir_metas'),
    path('metas/<int:pk>/adicionar/', adicionar_valor_metas, name='adicionar_valor_metas'),
]