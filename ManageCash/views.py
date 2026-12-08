from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .forms import RegisterForm, LoginForm, ProfileForm, AddCashForm, ExpenseForm
from .models import AddCash, Expense


def home(request):
    return render(request, 'ManageCash/home.html')

def register(request):
    form = RegisterForm(request.POST or None)
    if form.is_valid():
        data = form.cleaned_data
        user = User.objects.create_user(
            username=data['username'],
            email=data['email'],
            password=data['password'],
        )
        login(request, user)
        return redirect('dashboard')
    return render(request, 'ManageCash/register.html', {'form': form})


def user_login(request):
    form = LoginForm(request.POST or None)
    if form.is_valid():
        username = form.cleaned_data['username']
        password = form.cleaned_data['password']

        if '@' in username:
            found = User.objects.filter(email=username).first()
            if found:
                username = found.username

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        form.add_error(None, 'Wrong username/email or password.')
    return render(request, 'ManageCash/login.html', {'form': form})


def user_logout(request):
    logout(request)
    return redirect('home')


@login_required
def profile(request):
    form = ProfileForm(request.POST or None, instance=request.user)
    if form.is_valid():
        form.save()
        messages.success(request, 'Profile updated.')
        return redirect('profile')
    return render(request, 'ManageCash/profile.html', {'form': form})


@login_required
def dashboard(request):
    incomes = AddCash.objects.filter(user=request.user).order_by('-datetime')
    expenses = Expense.objects.filter(user=request.user).order_by('-datetime')
    total_income = sum(i.amount for i in incomes)
    total_expense = sum(e.amount for e in expenses)
    balance = total_income - total_expense

    return render(request, 'ManageCash/dashboard.html', {
        'incomes': incomes,
        'expenses': expenses,
        'total_income': total_income,
        'total_expense': total_expense,
        'balance': balance,
    })


@login_required
def add_cash(request):
    form = AddCashForm(request.POST or None)
    if form.is_valid():
        cash = form.save(commit=False)
        cash.user = request.user
        cash.save()
        messages.success(request, 'Cash added.')
        return redirect('dashboard')
    return render(request, 'ManageCash/transaction_form.html', {'form': form, 'kind': 'income', 'heading': 'Add Cash'})


@login_required
def add_expense(request):
    form = ExpenseForm(request.POST or None)
    if form.is_valid():
        expense = form.save(commit=False)
        expense.user = request.user
        expense.save()
        messages.success(request, 'Expense added.')
        return redirect('dashboard')
    return render(request, 'ManageCash/transaction_form.html', {'form': form, 'kind': 'expense', 'heading': 'Add Expense'})


@login_required
def delete_cash(request, cash_id):
    cash = get_object_or_404(AddCash, id=cash_id, user=request.user)
    if request.method == 'POST':
        cash.delete()
        messages.success(request, 'Cash deleted.')
    return redirect('dashboard')


@login_required
def delete_expense(request, expense_id):
    expense = get_object_or_404(Expense, id=expense_id, user=request.user)
    if request.method == 'POST':
        expense.delete()
        messages.success(request, 'Expense deleted.')
    return redirect('dashboard')
