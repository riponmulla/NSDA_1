from django.contrib import admin
from django.urls import path
from  Manage_app.views import* 

urlpatterns = [
    path('registerpage/', registerpage,name="registerpage" ),
    path('loginpage/', loginpage, name="loginpage" ),
    path('', logoutpage, name="logoutpage" ),
    path('dashbord/', dashbord, name="dashbord" ),  
    #---Cash 
    path('Add_cash/', Add_cash, name="Add_cash" ),
    path('cash_list/', cash_list, name="cash_list" ),
    path('update_add_cash/<str:u_id>', update_add_cash, name="update_add_cash" ),
    path('delete_add_cash/<str:d_id>', delete_add_cash, name="delete_add_cash" ),
    
    #----Expense--
    path('Add_expense/', Add_expense, name="Add_expense"),
    path('expense_list/', expense_list, name="expense_list"),  
]
