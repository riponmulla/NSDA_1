from django import forms 
from Manage_app.models import* 

class CashForm(forms.ModelForm):
    class Meta:
        model = Add_cashmodel
        fields = '__all__'
        exclude = ['user'] 
        
        widgets = {
            'datetime':forms.DateInput(attrs={'type':'datetime-local'})
        }
        
        
class ExpenseForm(forms.ModelForm):
    class Meta:
        model = Add_expenseModel
        fields = '__all__'
        exclude = ['user'] 
        
        widgets = {
            'datetime':forms.DateInput(attrs={'type':'datetime-local'})
        }