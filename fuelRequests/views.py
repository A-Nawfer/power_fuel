from django.shortcuts import render, redirect
from fuelStations.models import FuelStation
from fuel.models import FuelStocks
from accounts.models import User
from fuelRequests.models import fuelRequest
from consumers.models import Consumer, VehicleDetails
from django.contrib import messages


### CONSUMER ###


def fuel_requests(request):
    if 'consumer_session' in request.session:
        uObj = User.objects.get(email=request.session['consumer_session']).pk
        conObj = Consumer.objects.get(user=uObj).pk
        list_requests = fuelRequest.objects.filter(request_user_id=conObj)
        # .values('request_token', 'fuel_station_id', )
        context = {
            'list_requests': list_requests,
        }
        return render(request, 'consumer/requests.html', context)
    else:
        return redirect('consumer_index')
    
def send_fuel_request(request):
    if 'consumer_session' in request.session:
        uObj = User.objects.get(email=request.session['consumer_session']).pk
        conObj = Consumer.objects.get(user=uObj).pk
        vdObj = VehicleDetails.objects.get(consumer=conObj)
        fsList = FuelStation.objects.all()

        context = {
            'fsList': fsList,
            'vdObj': vdObj
        }

        if request.method == 'POST':
            token_no = request.POST['token_no']
            fuel_station = request.POST['fuel_station']
            fuel_type = request.POST['fuel_type']
            requested_quota = request.POST['requested_quota']
            fuel_obj = FuelStation.objects.get(branch_code=fuel_station)
            consumer = Consumer.objects.get(user=uObj)

            create_fuel_request = fuelRequest(
                        request_token=token_no,
                        fuel_station=fuel_obj,
                        fuel_type=fuel_type,
                        requesting_quota=requested_quota,
                        status='Pending',
                        request_user=consumer
                    )
            create_fuel_request.save()

            messages.success(request, 'Thank you for your request. We will get back to you as quickly as we can.')
        return render(request, 'consumer/send-fuel-request.html', context)
    else:
        return redirect('consumer_index')

### CONSUMER ###

### FUEL STATION ###


def fs_fuel_requests(request):
    if 'fs_admin_session' in request.session:
        uObj = User.objects.get(email=request.session['fs_admin_session']).pk
        adObj = FuelStation.objects.get(user=uObj).pk
        list_requests = fuelRequest.objects.filter(fuel_station=adObj)
        context = {
            'list_requests': list_requests,
        }
        return render(request, 'fuel_station/fuel_requests.html', context)
    else:
        return redirect('fs_admin_index')


def fs_fuel_request(request, id):
    get_request = fuelRequest.objects.get(id=id)
    get_vehicle = VehicleDetails.objects.get(consumer=get_request.request_user)

    # getting the session and petrol and diesel stock
    if 'fs_admin_session' in request.session:
        uObj = User.objects.get(email=request.session['fs_admin_session']).pk
        adObj = FuelStation.objects.get(user=uObj).pk
        get_petrol_stock = FuelStocks.objects.get(fuel_type='Petrol', fuel_station=adObj).stock
        get_diesel_stock = FuelStocks.objects.get(fuel_type='Diesel', fuel_station=adObj).stock
    
    # submit for approval, completed, cancel the request
    if request.method == 'POST':
            fuel_type = request.POST['fuel_type']
            status = request.POST['status']
            date = request.POST['date']
            time_slot = request.POST['time_slot']
            requested_quota = request.POST['requested_quota']

            if status == 'Approved':
                if fuel_type == 'Petrol':
                    update_petrol_stock = get_petrol_stock  - int(requested_quota)
                    fs = FuelStocks.objects.get(fuel_station=adObj, fuel_type='Petrol')
                    fs.stock = update_petrol_stock
                    fs.save()
                    get_request.time_slot = date + ' ' + '(' + time_slot + ')'
                    get_request.status='Approved'
                    get_request.save()
                    messages.success(request, 'The request was approved successfully!')
                    return redirect(fs_fuel_request, id)
                elif fuel_type == 'Diesel':
                    update_diesel_stock = get_diesel_stock - int(requested_quota)
                    fs = FuelStocks.objects.get(fuel_station=adObj, fuel_type='Diesel')
                    fs.stock = update_diesel_stock
                    fs.save()
                    get_request.time_slot = date + ' ' + '(' + time_slot + ')'
                    get_request.status='Approved'
                    get_request.save()
                    messages.success(request, 'The request was approved successfully!')
                    return redirect(fs_fuel_request, id)
            elif status == 'Cancelled':
                if fuel_type == 'Petrol':
                    update_petrol_stock = get_petrol_stock + int(requested_quota)
                    fs = FuelStocks.objects.get(fuel_station=adObj, fuel_type='Petrol')
                    fs.stock = update_petrol_stock
                    fs.save()
                    get_request.status='Cancelled'
                    get_request.save()
                    messages.success(request, 'The request was cancelled successfully!')
                    return redirect(fs_fuel_request, id)
                elif fuel_type == 'Diesel':
                    update_diesel_stock = get_diesel_stock + int(requested_quota)
                    fs = FuelStocks.objects.get(fuel_station=adObj, fuel_type='Diesel')
                    fs.stock = update_diesel_stock
                    fs.save()
                    get_request.status='Cancelled'
                    get_request.save()
                    messages.success(request, 'The request was cancelled successfully!')
                    return redirect(fs_fuel_request, id)
            elif status == 'Completed':
                    get_consumer = VehicleDetails.objects.get(consumer=get_request.request_user)
                    req_quota_val = int(requested_quota)
                    get_consumer.fuel_quota -= req_quota_val
                    get_consumer.save()
                    get_request.status='Completed'
                    get_request.save()
                    messages.success(request, 'The request was completed successfully!')
                    return redirect(fs_fuel_request, id)

    context = {
        'get_request': get_request,
        'get_vehicle': get_vehicle,
        'get_petrol_stock': get_petrol_stock,
        'get_diesel_stock': get_diesel_stock,
    }
    return render(request, 'fuel_station/fuel_request.html', context)

### FUEL STATION ###
