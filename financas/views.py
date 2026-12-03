from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Sum
from .forms import AgendamentoForm
from .forms import TransacaoForm, MetaForm
from .models import Transacao, LogTransacao
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Agendamento, Transacao, Meta
from decimal import Decimal


def registrar_log(request, acao, transacao, detalhes=""):
    LogTransacao.objects.create(
        usuario=request.user if request.user.is_authenticated else None,
        acao=acao,
        descricao=transacao.descricao,
        valor=transacao.valor,
        tipo=transacao.tipo,
        data_transacao=transacao.data,
        detalhes=detalhes,
    )

from datetime import date

def saldo(request):
    hoje = date.today()

    # Saldo ATUAL - só até hoje
    total_receitas_atual = Transacao.objects.filter(tipo='RECEITA', data__lte=hoje).aggregate(total=Sum('valor'))['total'] or 0
    total_despesas_atual = Transacao.objects.filter(tipo='DESPESA', data__lte=hoje).aggregate(total=Sum('valor'))['total'] or 0
    saldo_atual = round(total_receitas_atual - total_despesas_atual, 2)

    # Saldo PREVISTO - tudo, incluindo o futuro
    total_receitas_previsto = Transacao.objects.filter(tipo='RECEITA').aggregate(total=Sum('valor'))['total'] or 0
    total_despesas_previsto = Transacao.objects.filter(tipo='DESPESA').aggregate(total=Sum('valor'))['total'] or 0
    saldo_previsto = round(total_receitas_previsto - total_despesas_previsto, 2)

    return JsonResponse({
        'saldo_atual': saldo_atual,
        'saldo_previsto': saldo_previsto,
        'total_receitas_atual': round(total_receitas_atual, 2),
        'total_despesas_atual': round(total_despesas_atual, 2),
        'total_receitas_previsto': round(total_receitas_previsto, 2),
        'total_despesas_previsto': round(total_despesas_previsto, 2),
    })


def listar_transacoes(request):
    if request.method == "POST" and "excluir_selecionadas" in request.POST:
        ids = request.POST.getlist("selecionadas")
        Transacao.objects.filter(id__in=ids, usuario=request.user).delete()
        return redirect("listar_transacoes")
    
    transacoes = Transacao.objects.filter(usuario=request.user).order_by('-data')
    total_receitas = Transacao.objects.filter(tipo='RECEITA', usuario=request.user).aggregate(Sum('valor'))['valor__sum'] or 0
    total_despesas = Transacao.objects.filter(tipo='DESPESA', usuario=request.user).aggregate(Sum('valor'))['valor__sum'] or 0
    saldo = total_receitas - total_despesas

    return render(request, 'financas/listar_transacoes.html', {
        'transacoes': transacoes,
        'total_receitas': total_receitas,
        'total_despesas': total_despesas,
        'saldo': saldo,
    })

@csrf_exempt
def criar_transacao(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'Use o método POST'}, status=405)

    dados = json.loads(request.body)

    transacao = Transacao.objects.create(
        descricao=dados['descricao'],
        valor=dados['valor'],
        tipo=dados['tipo'],
        data=dados['data']
    )

    return JsonResponse({
        'id': transacao.id,
        'descricao': transacao.descricao,
        'valor': float(transacao.valor),
        'tipo': transacao.tipo,
        'data': str(transacao.data),
    }, status=201)

def home(request):
    return render(request, 'financas/home.html')

from django.shortcuts import redirect

def nova_transacao(request):
    if request.method == 'POST':
        form = TransacaoForm(request.POST)
        if form.is_valid():
            transacao = form.save(commit=False)
            if request.user.is_authenticated:
                transacao.usuario = request.user
            transacao.save()
            registrar_log(request, 'CRIOU', transacao, detalhes="Criou lançamento pelo formulário")
            messages.success(request, '✅ Transação registrada com sucesso!')
            return redirect('nova_transacao')
    else:
        form = TransacaoForm()
    return render(request, 'financas/nova_transacao.html', {'form': form})


def editar_transacao(request, pk):
    transacao = get_object_or_404(Transacao, pk=pk)
    # Só o dono pode editar - se tiver dono e não for ele, bloqueia
    if transacao.usuario and request.user.is_authenticated and transacao.usuario != request.user:
        messages.error(request, '⛔ Você só pode editar seus próprios lançamentos.')
        return redirect('listar_transacoes')

    if request.method == 'POST':
        form = TransacaoForm(request.POST, instance=transacao)
        if form.is_valid():
            transacao_editada = form.save()
            registrar_log(request, 'EDITOU', transacao_editada, detalhes=f"Editou lançamento ID {transacao_editada.pk}")
            messages.success(request, '✅ Lançamento atualizado com sucesso!')
            return redirect('listar_transacoes')
    else:
        form = TransacaoForm(instance=transacao)
    return render(request, 'financas/editar_transacao.html', {'form': form, 'transacao': transacao})

def excluir_transacao(request, pk):
    transacao = get_object_or_404(Transacao, pk=pk)
    if transacao.usuario and request.user.is_authenticated and transacao.usuario != request.user:
        messages.error(request, '⛔ Você só pode excluir seus próprios lançamentos.')
        return redirect('listar_transacoes')

    if request.method == 'POST':
            registrar_log(request, 'EXCLUIU', transacao, detalhes=f"Excluiu lançamento ID {transacao.pk}")
            transacao.delete()
            messages.success(request, '🗑️ Lançamento excluído com sucesso!')
            return redirect('listar_transacoes')
    return render(request, 'financas/excluir_transacao.html', {'transacao': transacao})

    
def listar_log(request):
    logs = LogTransacao.objects.all().order_by('-data_hora')
    return render(request, 'financas/listar_log.html', {'logs': logs})


def listar_agendamentos(request):
    agendamentos = Agendamento.objects.filter(efetivado=False).order_by('data_agendada')
    return render(request, 'financas/listar_agendamentos.html', {'agendamentos': agendamentos})

def criar_agendamento(request):
    if request.method == 'POST':
        form = AgendamentoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_agendamentos')
    else:
        form = AgendamentoForm()
    return render(request, 'financas/criar_agendamento.html', {'form': form})


def efetivar_agendamento(request, pk):
    ag = get_object_or_404(Agendamento, pk=pk)
    if not ag.efetivado:
        transacao = Transacao.objects.create(
            descricao=ag.descricao,
            valor=ag.valor,
            tipo=ag.tipo.upper(),
            data=ag.data_agendada,
            usuario=request.user
        )
        registrar_log(request, "CRIOU", transacao, detalhes=f"Efetivou agendamento: {ag.descricao}")
        ag.efetivado = True
        ag.save()
    return redirect('listar_agendamentos')

    
def editar_agendamento(request, pk):
    ag = get_object_or_404(Agendamento, pk=pk)
    if request.method == 'POST':
        form = AgendamentoForm(request.POST, instance=ag)
        if form.is_valid():
            form.save()
            return redirect('listar_agendamentos')
    else:
        form = AgendamentoForm(instance=ag)
    return render(request, 'financas/criar_agendamento.html', {'form': form})

def excluir_agendamento(request, pk):
    ag = get_object_or_404(Agendamento, pk=pk)
    ag.delete()
    return redirect('listar_agendamentos')

def saldo_page(request):
    hoje = date.today()

    total_receitas_atual = Transacao.objects.filter(tipo='RECEITA', data__lte=hoje).aggregate(total=Sum('valor'))['total'] or 0
    total_despesas_atual = Transacao.objects.filter(tipo='DESPESA', data__lte=hoje).aggregate(total=Sum('valor'))['total'] or 0
    saldo_atual = round(total_receitas_atual - total_despesas_atual, 2)

    total_receitas_previsto = Transacao.objects.filter(tipo='RECEITA').aggregate(total=Sum('valor'))['total'] or 0
    total_despesas_previsto = Transacao.objects.filter(tipo='DESPESA').aggregate(total=Sum('valor'))['total'] or 0
    saldo_previsto = round(total_receitas_previsto - total_despesas_previsto, 2)

    contexto = {
        'saldo_atual': saldo_atual,
        'saldo_previsto': saldo_previsto,
        'total_receitas_atual': round(total_receitas_atual, 2),
        'total_despesas_atual': round(total_despesas_atual, 2),
        'total_receitas_previsto': round(total_receitas_previsto, 2),
        'total_despesas_previsto': round(total_despesas_previsto, 2),
    }
    return render(request, 'financas/saldo.html', contexto)

def listar_metas(request):
    metas = Meta.objects.all().order_by('data_limite')
    return render(request, 'financas/listar_metas.html', {'metas': metas})

def criar_metas(request):
    if request.method == 'POST':
        form = MetaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_metas')
    else:
        form = MetaForm()
    return render(request, 'financas/criar_metas.html', {'form': form})

def editar_metas(request, pk):
    meta = get_object_or_404(Meta, pk=pk)
    if request.method == 'POST':
        form = MetaForm(request.POST, instance=meta)
        if form.is_valid():
            form.save()
            return redirect('listar_metas')
    else:
        form = MetaForm(instance=meta)
    return render(request, 'financas/criar_metas.html', {'form': form})

def excluir_metas(request, pk):
    meta = get_object_or_404(Meta, pk=pk)
    meta.delete()
    return redirect('listar_metas')


def adicionar_valor_metas(request, pk):
    meta = get_object_or_404(Meta, pk=pk)
    if request.method == 'POST':
        valor = Decimal(request.POST.get('valor', 0))
        meta.valor_atual = meta.valor_atual + valor
        meta.save()
        return redirect('listar_metas')
    return render(request, 'financas/adicionar_valor.html', {'meta': meta})