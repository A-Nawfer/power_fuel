from django.shortcuts import render, redirect, HttpResponseRedirect
from django.urls import reverse
from django.db.models import Q
from django.contrib import messages
from .models import FuelStocks, FuelStation
from accounts.models import User

### FUEL STATION ###


def fs_fuel_stocks(request):
    if 'fs_admin_session' in request.session:
        userId = User.objects.get(email=request.session['fs_admin_session']).pk
        fsObj = FuelStation.objects.get(user_id=userId)
        stocksObj = FuelStocks.objects.filter(fuel_station=fsObj)

        return render(request, 'fuel_station/fuel_stocks.html', {'stocksObj': stocksObj})
    else:
        return redirect('fs_admin_index')


def add_fuel_stock(request):
    if 'fs_admin_session' in request.session:
        if request.method == 'POST':
            fuelType = request.POST['fuel-type']
            fuelStock = request.POST['fuel-stock']

            userId = User.objects.get(
                email=request.session['fs_admin_session']).pk
            fsObj = FuelStation.objects.get(user_id=userId)

            isExists = FuelStocks.objects.filter(
                Q(fuel_type=fuelType) & Q(fuel_station=fsObj)).first()

            if isExists is None:
                add_fuelStock = FuelStocks(
                    fuel_type=fuelType,
                    stock=fuelStock,
                    fuel_station=fsObj
                )

                add_fuelStock.save()

                messages.success(request, fuelType +
                                 ' added to the stocks list successfully.')

            else:
                messages.error(request, 'Requested record is already exists.')

        return render(request, 'fuel_station/add_fuel_stock.html')
    else:
        return redirect('fs_admin_index')


def edit_fuel_stock(request, id):
    if 'fs_admin_session' in request.session:
        stocksObj = FuelStocks.objects.filter(id=id).values(
            'id', 'fuel_type', 'stock'
        )

        if request.method == 'POST':
            fuelStock = request.POST['fuel-stock']

            fs = FuelStocks.objects.get(id=id)
            fs.stock = fuelStock
            fs.save()

            messages.success(request, 'Fuel quota updated successfully.')

        return render(request, 'fuel_station/edit_fuel_stock.html', {'stocksObj': stocksObj})

    else:
        return redirect('fs_admin_index')


def delete_fuel_stock(request, id):
    if 'fs_admin_session' in request.session:
        fs = FuelStocks.objects.get(id=id)
        fs.delete()
        return HttpResponseRedirect(reverse('fs_fuel_stocks'))
    else:
        return redirect('fs_admin_index')

### FUEL STATION ###


### SUPER ADMIN ###


def pf_fuel_stocks(request):
    if 'pf_admin_session' in request.session:
        all_fuel_stocks = FuelStation.objects.filter(fuelstocks__isnull=False).values(
            'fuelstocks__fuel_type', 'fuelstocks__stock', 'branch_name', 'fuelstocks__created_date', 'fuelstocks__updated_date'
        ).distinct()

        return render(request, 'super_admin/fuel_stocks.html', {'allStocksObj': all_fuel_stocks})
    else:
        return redirect('pf_admin_index')

### SUPER ADMIN ###
