from django import forms
from .models import Transacao
from .models import Agendamento
from .models import Meta



class TransacaoForm(forms.ModelForm):
    class Meta:
        model = Transacao
        fields = ['descricao', 'valor', 'tipo', 'data']
        widgets = {
            'data': forms.DateInput(attrs={'type': 'date'}),
        }

class AgendamentoForm(forms.ModelForm):
    class Meta:
        model = Agendamento
        fields = ['descricao', 'valor', 'tipo', 'data_agendada']
        widgets = {
            'data_agendada': forms.DateInput(attrs={'type': 'date'}),
        }


class MetaForm(forms.ModelForm):
    class Meta:
        model = Meta
        fields = ['descricao', 'valor_objetivo', 'valor_atual', 'data_limite']
        widgets = {
            'data_limite': forms.DateInput(attrs={'type': 'date'}),
        }