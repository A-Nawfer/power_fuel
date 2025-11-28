from django.shortcuts import render, redirect, HttpResponseRedirect
from django.urls import reverse
from django.db.models import Q
from django.contrib import messages
from .models import FuelQuota

# Create your views here.


def fuel_quota_list(request):
    if 'pf_admin_session' in request.session:
        quotaList = FuelQuota.objects.all()
        return render(request, 'super_admin/fuel_quota_list.html', {'quotaList': quotaList})
    else:
        return redirect('super_admin_index')


def allocate_fuel_quota(request):
    if 'pf_admin_session' in request.session:
        if request.method == 'POST':
            vehicleType = request.POST['vehicle-type']
            fuelType = request.POST['fuel-type']
            quota = request.POST['fuel-quota']

            isExists = FuelQuota.objects.filter(
                Q(vehicle_type=vehicleType) & Q(fuel_type=fuelType)).first()

            if isExists is not None:
                messages.error(
                    request, 'Sorry, the request for the selected vehicle type and fuel type already exists.')
            else:
                allocateQuota = FuelQuota(
                    vehicle_type=vehicleType,
                    fuel_type=fuelType,
                    quota=quota
                )
                allocateQuota.save()
                messages.success(
                    request, 'Fuel quota allocated successfully.')
        return render(request, 'super_admin/allocate_fuel_quota.html')
    else:
        return redirect('super_admin_index')


def edit_fuel_quota(request, id):
    if 'pf_admin_session' in request.session:
        fqObj = FuelQuota.objects.filter(id=id).values(
            'id', 'vehicle_type', 'fuel_type', 'quota'
        )

        if request.method == 'POST':
            fuelQuota = request.POST['fuel-quota']

            fq = FuelQuota.objects.get(id=id)
            fq.quota = fuelQuota
            fq.save()

            messages.success(request, 'Fuel quota updated successfully.')

        return render(request, 'super_admin/edit_fuel_quota.html', {'fqObj': fqObj})

    else:
        return redirect('super_admin_index')


def delete_fuel_quota(request, id):
    if 'pf_admin_session' in request.session:
        fq = FuelQuota.objects.get(id=id)
        fq.delete()
        return HttpResponseRedirect(reverse('fuel_quota'))
    else:
        return redirect('super_admin_index')
