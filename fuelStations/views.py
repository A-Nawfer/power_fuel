from django.conf import settings
from django.shortcuts import render, redirect, HttpResponseRedirect
from django.urls import reverse
from django.contrib.auth.hashers import make_password
from django.contrib.auth.models import User as DjangoUser
from django.contrib import messages
from django.db.models import Q
from django.core.mail import EmailMessage
from .models import User, FuelStation

### SUPER ADMIN ###


def fuel_stations(request):
    if 'pf_admin_session' in request.session:
        fsList = User.objects.filter(user_role="Fuel Station").values(
            'id', 'email', 'active_status', 'fuelstation__branch_code', 'fuelstation__branch_name', 'fuelstation__manager', 'fuelstation__location'
        )
        return render(request, "super_admin/fuel_stations.html", {'fs_list': fsList})
    else:
        return redirect('super_admin_index')



def add_fuel_station(request):

    if 'pf_admin_session' in request.session:

        if request.method == 'POST':
            branchCode = request.POST['branch-code']
            branchName = request.POST['branch-name']
            managerName = request.POST['manager-name']
            email = request.POST['email']
            locationAddress = request.POST['location-address']

            password = create_password()

            encrypted_password = make_password(password)

            is_b_code_exists = FuelStation.objects.filter(
                branch_code=branchCode).first()
            is_email_exists = User.objects.filter(email=email).first()

            if is_email_exists is not None:
                messages.error(
                    request, 'User with this email is already exists.')

            else:
                if is_b_code_exists is not None:
                    messages.error(
                        request, 'This branch code is already exists.')

                else:
                    create_user = User(
                        username='',
                        fullname='',
                        email=email,
                        password=encrypted_password,
                        user_role='Fuel Station',
                        active_status=True)


                    create_user.save()

                    user_obj = User.objects.get(email=email)

                    create_fuel_station = FuelStation(
                        user=user_obj,
                        branch_code=branchCode,
                        branch_name=branchName,
                        location=locationAddress,
                        manager=managerName
                    
                    )

                    create_fuel_station.save()

                    recipient = User.objects.filter(email=email).first()
                    #please correct the link once it deployed on aws (imp**)
                    if recipient is not None:
                        subject = 'Power Fuel Login Credentials'
                        email_body = f'Hi {managerName},\n'\
                            f'Thank you for registering in Power Fuel.\n\n' \
                            f'Your login credentials as follow:\n' \
                            f'Email: {email}\n' \
                            f'Password: {password}\n\n'\
                            f'Click on the given link to access the Power Fuel: \n'\
                            f'http://127.0.0.1:8000/fs-admin \n\n'\
                            f'Thank you,\n' \
                            f'Power Fuel'
                        email_from = settings.EMAIL_HOST_USER
                        recipient_list = [email]

                        message = EmailMessage(
                            subject, email_body, email_from, recipient_list)
                        message.send()

                        messages.success(
                            request, 'Fuel Station successfully created and mail has been sent.')

                    else:
                        messages.error(
                            request, f'There was an error on sending an email to {email}')

        return render(request, "super_admin/add_fuel_station.html")

    else:
        return redirect('super_admin_index')


def edit_fuel_station(request, id):
    if 'pf_admin_session' in request.session:
        fsObj = User.objects.filter(id=id).values(
            'id', 'email', 'active_status', 'fuelstation__branch_code', 'fuelstation__branch_name', 'fuelstation__manager', 'fuelstation__location'
        )

        if request.method == 'POST':
            branchName = request.POST['branch-name']
            managerName = request.POST['manager-name']
            status = request.POST['status']

            user = User.objects.get(id=id)
            user.active_status = status

            fs = FuelStation.objects.get(user_id=id)
            fs.branch_name = branchName
            fs.manager = managerName

            user.save()
            fs.save()

            messages.success(request, 'Fuel Station updated successfully.')

        return render(request, 'super_admin/edit_fuel_station.html', {'fsObj': fsObj})

    else:
        return redirect('super_admin_index')


def delete_fuel_station(request, id):
    if 'pf_admin_session' in request.session:
        user = User.objects.get(id=id)
        fs = FuelStation.objects.get(user_id=id)
        fs.delete()
        user.delete()
        return HttpResponseRedirect(reverse('fuel_stations'))

    else:
        return redirect('super_admin_index')


def create_password():
    password = DjangoUser.objects.make_random_password(length=8)
    return password


### SUPER ADMIN ###
