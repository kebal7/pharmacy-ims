from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),

    # Drug management
    path('drugs/', views.drug_list, name='drug_list'),
    path('drugs/add/', views.add_drug, name='add_drug'),
    path('drugs/<int:pk>/update/', views.update_drug, name='drug_update'),
    path('drugs/<int:pk>/delete/', views.delete_drug, name='drug_delete'),

    # Category and supplier
    path('categories/add/', views.add_category, name='add_category'),
    path('suppliers/add/', views.add_supplier, name='add_supplier'),
]
