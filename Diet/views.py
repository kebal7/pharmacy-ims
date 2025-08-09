from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Drug, Category, Supplier
from .forms import DrugForm, CategoryForm, SupplierForm

# Dashboard view
@login_required
def dashboard(request):
    drugs = Drug.objects.all()
    total_stock = sum(drug.quantity for drug in drugs)
    low_stock = drugs.filter(quantity__lt=10)
    expiry_alert = [drug for drug in drugs if drug.is_expired() or drug.is_near_expiry()]

    return render(request, 'Diet/dashboard.html', {
        'total_stock': total_stock,
        'low_stock': low_stock,
        'expiry_alert': expiry_alert
    })

# List all drugs
@login_required
def drug_list(request):
    drugs = Drug.objects.all().order_by('name')
    return render(request, 'Diet/drug_list.html', {'drugs': drugs})

# Add a new drug
@login_required
def add_drug(request):
    print("=== add_drug view called ===")
    if request.method == 'POST':
        form = DrugForm(request.POST)
        if form.is_valid():
            print("Form is valid. Saving...")
            form.save()
            return redirect('drug_list')
        else:
            print("Form errors:", form.errors)
    else:
        form = DrugForm()
    return render(request, 'Diet/drug_form.html', {'form': form, 'title': 'Add Drug'})

# Update existing drug
@login_required
def update_drug(request, pk):
    drug = get_object_or_404(Drug, pk=pk)
    if request.method == 'POST':
        form = DrugForm(request.POST, instance=drug)
        if form.is_valid():
            form.save()
            return redirect('drug_list')
    else:
        form = DrugForm(instance=drug)
    return render(request, 'Diet/drug_form.html', {'form': form, 'title': 'Update Drug'})

# Delete drug
@login_required
def delete_drug(request, pk):
    drug = get_object_or_404(Drug, pk=pk)
    if request.method == 'POST':
        drug.delete()
        return redirect('drug_list')
    return render(request, 'Diet/delete_confirm.html', {'drug': drug})

# Add new category
@login_required
def add_category(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('drug_list')
    else:
        form = CategoryForm()
    return render(request, 'Diet/category_form.html', {'form': form})

# Add new supplier
@login_required
def add_supplier(request):
    if request.method == 'POST':
        form = SupplierForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('drug_list')
    else:
        form = SupplierForm()
    return render(request, 'Diet/supplier_form.html', {'form': form})
    return render(request, 'Diet/dashboard.html')
