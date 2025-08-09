from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from Diet.models import Drug
from Diet.forms import DrugForm

@login_required
def dashboard(request):
    drugs = Drug.objects.all()
    total_stock = sum(drug.quantity for drug in drugs)
    low_stock = drugs.filter(quantity__lt=10)
    expiring_soon = [drug for drug in drugs if drug.is_expiring_soon()]
    expired = [drug for drug in drugs if drug.is_expired()]

    return render(request, 'Diet'
    '/dashboard.html', {
        'total_stock': total_stock,
        'low_stock': low_stock,
        'expiring_soon': expiring_soon,
        'expired': expired,
    })

@login_required
def drug_list(request):
    drugs = Drug.objects.all()
    return render(request, 'Diet/drug_list.html', {'drugs': drugs})


@login_required
def drug_add(request):
    if request.method == 'POST':
        form = DrugForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('drug_list')
    else:
        form = DrugForm()
    return render(request, 'pharmastock/drug_form.html', {'form': form})

@login_required
def drug_edit(request, pk):
    drug = get_object_or_404(Drug, pk=pk)
    if request.method == 'POST':
        form = DrugForm(request.POST, instance=drug)
        if form.is_valid():
            form.save()
            return redirect('drug_list')
    else:
        form = DrugForm(instance=drug)
    return render(request, 'pharmastock/drug_form.html', {'form': form})

@login_required
def drug_delete(request, pk):
    drug = get_object_or_404(Drug, pk=pk)
    if request.method == 'POST':
        drug.delete()
        return redirect('drug_list')
    return render(request, 'pharmastock/delete_confirm.html', {'drug': drug})
# in pharmastock/views.py

from django.shortcuts import render

def dashboard(request):
    # Your logic for the dashboard goes here
    # For example, you might want to get a count of all drugs or suppliers
    context = {
        'message': 'Welcome to the dashboard!'
    }
    return render(request, 'dashboard.html', context)
