from django.shortcuts import render, redirect
from fuelStations.models import FuelStation
from .models import Consumer, VehicleDetails


### CONSUMER ###
def stations_list(request):
    if 'consumer_session' in request.session:
        fs_list = FuelStation.objects.all()

        context = {
            'fs_list': fs_list
        }

        return render(request, 'consumer/stations-list.html', context)

    else:
        return render(request, 'consumer/index.html')

### CONSUMER ###


### SUPER ADMIN ###
def consumers_list(request):
    if 'pf_admin_session' in request.session:
        consumersList = Consumer.objects.filter(user__user_role='Consumer').values(
            'user__fullname', 
            'user__email',
            'mobile_number',
            'nic_number',
            'address',
            'vehicledetails__vehicle_type',
            'vehicledetails__fuel_type',
            'vehicledetails__vehicle_number',
            'vehicledetails__chassis_number',
        )
        
        context = {
            'consumersList': consumersList,
        }

        return render(request, "super_admin/consumers.html", context)
    else:
        return redirect('super_admin_index')