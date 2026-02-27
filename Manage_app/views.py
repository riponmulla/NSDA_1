from django.shortcuts import render, redirect 
from django.contrib.auth import authenticate, login, logout 
from Manage_app.models import * 
from  django.contrib import messages 
from django.contrib.auth.decorators import login_required  
from Manage_app.forms import* 
from django.db.models import Sum

# Create your views here.
def registerpage(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password1")
        confirm_password = request.POST.get("password2")
        
        username_exist = Customusermodel.objects.filter(username  = username).exists()
        email_exist = Customusermodel.objects.filter (email  =email).exists() 
        if username_exist or email_exist:
            messages.error(request, "Username and email exists ")
            return redirect ("registerpage") 
        if password == confirm_password:
            Customusermodel.objects.create_user(
                username=username,
                email=email,
                password=confirm_password
            )
            messages.success(request, "user login successfull ")
            return redirect("loginpage")
            
        else:
            messages.error(request, "Password and email both do not same ")
            return redirect("registerpage") 
            
    return render(request, "auth/registerpage.html")



def loginpage(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password1")
        
        user = authenticate(request, username = username, password = password)
        if  user:
            login (request, user)
            return redirect("dashbord")
            messages.success(request, "Login successfull ")
        
    return render(request, "auth/loginpage.html")


def logoutpage(request):
    logout (request)
    return redirect("loginpage") 

@login_required
def dashbord(request): 
    total_cash = Add_cashmodel.objects.filter(user = request.user).aggregate(total_amout = Sum('amount'))['total_amout'] or 0 
    
    total_expense = Add_cashmodel.objects.filter(user = request.user).aggregate(total_amout = Sum('amount'))['total_amout'] or 0 
    total_balanece = total_cash - total_expense
    context = {
        "total_cash":total_cash,
        "total_expense":total_expense,
        "total_balanece":total_balanece,
    }
    
    
    return render(request, "master/dashbord.html", context)     

def Add_cash(request):
    if request.method == "POST":
        cash_form = CashForm(request.POST) 
        if cash_form.is_valid():
            tmp = cash_form.save(commit=False) 
            tmp.user = request.user 
            tmp.save() 
            return redirect("cash_list")
    else:
        cash_form = CashForm()
    context = {
        "cash_form":cash_form
    }
        
    return render(request, "cash/Add_cash.html", context) 

 

def cash_list(request):
    cash_data = Add_cashmodel.objects.filter(user= request.user) 
    context = {
        "cash_data":cash_data
    }
    
    return render (request,  "cash/cash_list.html", context) 



 
def update_add_cash(request, u_id):
    cash_update = Add_cashmodel.objects.get(id = u_id) 
    if request.method == "POST":
        cash_form = CashForm(request.POST, instance=cash_update) 
        if cash_form.is_valid():
            tmp = cash_form.save(commit=False) 
            tmp.user = request.user 
            tmp.save() 
            return redirect("cash_list")
    else:
        cash_form = CashForm(instance=cash_update) 
    context = {
        "cash_form":cash_form
    }
        
    return render(request, "cash/Add_cash.html", context) 


def delete_add_cash(request, d_id):
    cash_update = Add_cashmodel.objects.get(id = d_id).delete() 
    return redirect("cash_list")  



def Add_expense(request):
    if request.method == "POST":
        expense_form = ExpenseForm(request.POST) 
        if expense_form.is_valid():
            tmp = expense_form.save(commit=False) 
            tmp.user = request.user 
            tmp.save()
            return redirect("expense_list")
    else:
        expense_form = ExpenseForm()
    context = {
        "expense_form":expense_form
    }
    
    return render(request, "expense/Add_expense.html", context)  


def expense_list(request):
    expense_data = Add_expenseModel.objects.filter(user = request.user)
    context = {
        "expense_data":expense_data
    }
    return render(request, "expense/expense_list.html", context)   


def update_expense(request, e_id):
    expense_data = Add_expenseModel.objects.get(id = e_id)
    if request.method == "POST":
        expense_form = ExpenseForm(request.POST, instance=expense_data) 
        if expense_form.is_valid():
            tmp = expense_form.save(commit=False) 
            tmp.user = request.user 
            tmp.save()
            return redirect("expense_list")
    else:
        expense_form = ExpenseForm(instance=expense_data)
    context = {
        "expense_form":expense_form,
        "expense_data": expense_data,
    }
    
    return render(request, "expense/Add_expense.html", context)  

