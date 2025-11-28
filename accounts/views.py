from django.core.mail import EmailMessage
import uuid
from django.conf import settings
from django.shortcuts import render, redirect, HttpResponse
from django.contrib.auth.hashers import make_password, check_password
from django.contrib.auth.models import User as DjangoUser
from django.contrib import messages
from django.db.models import Q
from .models import User, ResetPasswordToken
from consumers.models import Consumer, VehicleDetails
from fuelQuota.models import FuelQuota
from fuelStations.models import FuelStation
from fuelRequests.models import fuelRequest


### SUPER ADMIN AUTHENTICATION ###


def super_admin_index(request):
    if 'pf_admin_session' in request.session:
        return redirect('super_admin_dashboard')

    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        if username != '' or password != '':
            user_obj = User.objects.filter(username=username).first()
            if user_obj is None:
                messages.error(request, 'Username or Password is invalid.')

            else:
                db_password = user_obj.password
                is_password_valid = check_password(password, db_password)
                if is_password_valid:
                    logged_in_user = user_obj.username
                    request.session['pf_admin_session'] = logged_in_user
                    return redirect('super_admin_dashboard')

                else:
                    messages.error(
                        request, 'Username or Password is invalid.')

        else:
            messages.error(
                request, 'Username and Password cannot be blank!')

    return render(request, "super_admin/index.html")


def super_admin_dashboard(request):
    if 'pf_admin_session' in request.session:
        requests_count = fuelRequest.objects.all().count()
        fs_count = FuelStation.objects.all().count()
        consumers_conunt = Consumer.objects.all().count()
        recent_fs = FuelStation.objects.all().order_by('-created_date')[:5]
        recent_consumers = VehicleDetails.objects.all().order_by('-created_date')[:5]

        context = {
            'requests_count': requests_count,
            'fs_count': fs_count,
            'consumers_conunt': consumers_conunt,
            'recent_fs': recent_fs,
            'recent_consumers': recent_consumers,
        }

        return render(request, "super_admin/dashboard.html", context)
    else:
        return redirect('super_admin_index')


def super_admin_logout(request):
    try:
        del request.session['pf_admin_session']
        return redirect('super_admin_index')
    except Exception as e:
        print(e)
        return redirect('super_admin_index')


def super_admin_account(request):
    if 'pf_admin_session' in request.session:
        user = User.objects.get(username=request.session['pf_admin_session'])
        context = {
            'user': user,
        }
        return render(request, "super_admin/account.html", context)
    else:
        return redirect('super_admin_index')


def super_admin_forgot_password(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']

        try:
            userObj = User.objects.get(username=username, email=email, user_role='Super Admin')

            token = str(uuid.uuid4())
            newRpwToken = ResetPasswordToken(user=userObj, token=token)
            newRpwToken.save()

            subject = 'Reset Your Power Fuel Account Password'
            email_body = f'Hello {userObj.fullname},\n' \
                         f'Click the below link to reset your password:\n' \
                         f'http://127.0.0.1:8000/pf-admin/reset-password/{token}\n\n' \
                         f'Thank you,\n' \
                         f'Power Fuel Team'
            email_from = settings.EMAIL_HOST_USER
            recipient_list = [userObj.email]

            message = EmailMessage(subject, email_body,
                                   email_from, recipient_list)
            message.send()

            messages.success(request, f'Your reset password link has been sent to your email.\n'
                                      f'Please check your email inbox')

        except Exception as e:
            print(e)
            messages.error(request, 'Invalid email address!')

    return render(request, 'super_admin/forgot-password.html')


def super_admin_reset_password(request, token):

    context = {
        'token': token
    }

    try:
        rpwUserObj = ResetPasswordToken.objects.filter(token=token).first()

        if rpwUserObj is None:
            return HttpResponse('Password Reset Failed. Your password reset token has been expired or is no longer active.')

        else:
            if request.method == 'POST':
                userId = rpwUserObj.user_id
                newPassword = request.POST['nPassword']
                encPassword = make_password(newPassword)

                userObj = User.objects.get(id=userId)
                userObj.password = encPassword
                userObj.save()

                rpwTokenObj = ResetPasswordToken.objects.get(token=token)
                rpwTokenObj.delete()

                messages.success(
                    request, 'You have successfully updated your password.')

    except Exception as e:
        print(e)

    return render(request, 'super_admin/reset-password.html', context)

### SUPER ADMIN AUTHENTICATION ###


### FUEL STATION AUTHENTICATION ###

def fs_admin_index(request):
    if 'fs_admin_session' in request.session:
        return redirect('fs_admin_dashboard')

    if request.method == 'POST':
        email = request.POST['email']
        password = request.POST['password']

        if email != '' or password != '':
            user_obj = User.objects.filter(
                email=email, user_role='Fuel Station').first()
            if user_obj is None:
                messages.error(request, 'Email or Password is invalid.')

            else:
                db_password = user_obj.password
                is_password_valid = check_password(password, db_password)
                if is_password_valid:
                    logged_in_user = user_obj.email
                    request.session['fs_admin_session'] = logged_in_user
                    return redirect('fs_admin_dashboard')

                else:
                    messages.error(
                        request, 'Email or Password is invalid.')

        else:
            messages.error(
                request, 'Email and Password cannot be blank!')

    return render(request, "fuel_station/index.html")


def fs_admin_dashboard(request):
    if 'fs_admin_session' in request.session:
        fsUserObj = User.objects.get(email=request.session['fs_admin_session'])
        fsObj = FuelStation.objects.get(user=fsUserObj)
        req_count = fuelRequest.objects.filter(fuel_station=fsObj).count()
        pReq_count = fuelRequest.objects.filter(fuel_station=fsObj, status='pending').count()
        sReq_count = fuelRequest.objects.filter(fuel_station=fsObj, status='Completed').count()
        recent_req = fuelRequest.objects.filter(fuel_station=fsObj).order_by('-created_date')[:5]

        context = {
            'req_count': req_count,
            'pReq_count': pReq_count,
            'sReq_count': sReq_count,
            'recent_req': recent_req,
        }

        return render(request, "fuel_station/dashboard.html", context)
    else:
        return redirect('fs_admin_index')


def fs_admin_logout(request):
    try:
        del request.session['fs_admin_session']
        return redirect('fs_admin_index')
    except Exception as e:
        print(e)
        return redirect('fs_admin_index')


def fs_admin_account(request):
    if 'fs_admin_session' in request.session:
        user = User.objects.get(email=request.session['fs_admin_session'])
        fs = FuelStation.objects.get(user_id=user.pk)

        context = {
            'user': user,
            'fs': fs,
        }

        return render(request, "fuel_station/account.html", context)

    else:
        return redirect('fs_admin_index')


def fs_admin_forgot_password(request):
    if request.method == 'POST':
        email = request.POST['email']

        try:
            userObj = User.objects.get(email=email, user_role='Fuel Station')
            fsObj = FuelStation.objects.get(user_id=userObj.pk)

            token = str(uuid.uuid4())
            newRpwToken = ResetPasswordToken(user=userObj, token=token)
            newRpwToken.save()

            subject = 'Reset Your Power Fuel Account Password'
            email_body = f'Hello {fsObj.manager},\n' \
                         f'Click the below link to reset your password:\n' \
                         f'http://127.0.0.1:8000/fs-admin/reset-password/{token}\n\n' \
                         f'Thank you,\n' \
                         f'Power Fuel Team'
            email_from = settings.EMAIL_HOST_USER
            recipient_list = [userObj.email]

            message = EmailMessage(subject, email_body,
                                   email_from, recipient_list)
            message.send()

            messages.success(request, f'Your reset password link has been sent to your email.\n'
                                      f'Please check your email inbox')

        except Exception as e:
            print(e)
            messages.error(request, 'Invalid email address!')

    return render(request, 'fuel_station/forgot-password.html')


def fs_admin_reset_password(request, token):
    context = {
        'token': token
    }

    try:
        rpwUserObj = ResetPasswordToken.objects.filter(token=token).first()

        if rpwUserObj is None:
            return HttpResponse('Password Reset Failed. Your password reset token has been expired or is no longer active.')

        else:
            if request.method == 'POST':
                userId = rpwUserObj.user_id
                newPassword = request.POST['nPassword']
                encPassword = make_password(newPassword)

                userObj = User.objects.get(id=userId)
                userObj.password = encPassword
                userObj.save()

                rpwTokenObj = ResetPasswordToken.objects.get(token=token)
                rpwTokenObj.delete()

                messages.success(
                    request, 'You have successfully updated your password.')

    except Exception as e:
        print(e)

    return render(request, 'consumer/reset-password.html', context)

### FUEL STATION AUTHENTICATION ###


### CONSUMER AUTHENTICATION ###


def consumer_index(request):
    if 'consumer_session' in request.session:
        return redirect('consumer_home')
    else:
        return render(request, 'consumer/index.html')


def consumer_login(request):
    if 'consumer_session' in request.session:
        return redirect('consumer_home')

    if request.method == 'POST':
        email = request.POST['email']
        password = request.POST['password']

        user_obj = User.objects.filter(
            email=email, user_role='Consumer').first()
        if user_obj is None:
            messages.error(request, 'Email or Password is invalid.')

        else:
            db_password = user_obj.password
            is_password_valid = check_password(password, db_password)
            if is_password_valid:
                logged_in_user = user_obj.email
                request.session['consumer_session'] = logged_in_user
                return redirect('consumer_home')

            else:
                messages.error(
                    request, 'Email or Password is invalid.')

    return render(request, 'consumer/login.html')


def consumer_home(request):
    if 'consumer_session' in request.session:
        userObj = User.objects.get(
            email=request.session['consumer_session']).pk
        consumerObj = Consumer.objects.get(user=userObj).pk
        vehicleObj = VehicleDetails.objects.get(consumer=consumerObj)
        eligibleQuota = FuelQuota.objects.get(
            vehicle_type=vehicleObj.vehicle_type, fuel_type=vehicleObj.fuel_type).quota

        context = {
            'vehicleNumber': vehicleObj.vehicle_number,
            'vehicleType': vehicleObj.vehicle_type,
            'fuelType': vehicleObj.fuel_type,
            'eligibleQuota': eligibleQuota,
            'fuelQuota': vehicleObj.fuel_quota
        }

        return render(request, 'consumer/home.html', context)

    else:
        return redirect('consumer_index')


def consumer_register(request):
    if request.method == 'POST':
        fullName = request.POST['full_name']
        nicNumber = request.POST['nic_number']
        mobileNumber = request.POST['mobile_number']
        address = request.POST['address']
        email = request.POST['email']
        password = request.POST['password']
        vehicleType = request.POST['vehicle_type']
        vehicleNumber = request.POST['vehicle_number']
        chassisNumber = request.POST['chassis_number']
        fuelType = request.POST['fuel_type']

        encrypted_password = make_password(password)

        is_user_exists = User.objects.filter(email=email).first()
        is_nic_exists = Consumer.objects.filter(nic_number=nicNumber).first()
        is_vehicle_exists = VehicleDetails.objects.filter(
            Q(vehicle_number=vehicleNumber) | Q(chassis_number=chassisNumber)).first()

        if is_user_exists is not None:
            messages.error(
                request, 'User with this email is already exists.')

        else:
            if is_nic_exists is not None:
                messages.error(
                    request, 'User with this NIC number is already exists.')

            else:
                if is_vehicle_exists is not None:
                    messages.error(
                        request, 'Vehicle with this vehicle number or chassis number is already exists.')

                else:
                    create_user = User(
                        username='',
                        fullname=fullName,
                        email=email,
                        password=encrypted_password,
                        user_role='Consumer',
                        active_status=True
                    )

                    create_user.save()

                    # ------------------------------------- #

                    userObj = User.objects.get(email=email)

                    create_consumer = Consumer(
                        user=userObj,
                        nic_number=nicNumber,
                        mobile_number=mobileNumber,
                        address=address
                    )

                    create_consumer.save()

                    # ------------------------------------- #

                    consumerObj = Consumer.objects.get(user=userObj)
                    fuelQuota = FuelQuota.objects.get(
                        vehicle_type=vehicleType, fuel_type=fuelType).quota

                    create_vehicleDetails = VehicleDetails(
                        consumer=consumerObj,
                        vehicle_type=vehicleType,
                        vehicle_number=vehicleNumber,
                        chassis_number=chassisNumber,
                        fuel_type=fuelType,
                        fuel_quota=fuelQuota
                    )

                    create_vehicleDetails.save()

                    messages.success(
                        request, 'Your account has been created successfully. Now you can login to the system!')

    return render(request, 'consumer/register.html')


def consumer_logout(request):
    try:
        del request.session['consumer_session']
        return redirect('consumer_index')
    except Exception as e:
        print(e)
        return redirect('consumer_index')


def consumer_account(request):
    if 'consumer_session' in request.session:
        userObj = User.objects.get(
            email=request.session['consumer_session'])
        consumerObj = Consumer.objects.get(user=userObj.pk)
        vehicleObj = VehicleDetails.objects.get(consumer=consumerObj.pk)

        context = {
            'user': userObj,
            'consumer': consumerObj,
            'vehicle': vehicleObj,

        }

        return render(request, 'consumer/account.html', context)

    else:
        return redirect('consumer_index')


def consumer_forgot_password(request):
    if request.method == 'POST':
        email = request.POST['email']

        try:
            userObj = User.objects.get(email=email, user_role='Consumer')

            token = str(uuid.uuid4())
            newRpwToken = ResetPasswordToken(user=userObj, token=token)
            newRpwToken.save()

            subject = 'Reset Your Power Fuel Account Password'
            email_body = f'Hello {userObj.fullname},\n' \
                         f'Click the below link to reset your password:\n' \
                         f'http://127.0.0.1:8000/reset-password/{token}\n\n' \
                         f'Thank you,\n' \
                         f'Power Fuel Team'
            email_from = settings.EMAIL_HOST_USER
            recipient_list = [userObj.email]

            message = EmailMessage(subject, email_body,
                                   email_from, recipient_list)
            message.send()

            messages.success(request, f'Your reset password link has been sent to your email.\n'
                                      f'Please check your email inbox')

        except Exception as e:
            print(e)
            messages.error(request, 'Invalid email address!')

    return render(request, 'consumer/forgot-password.html')


def consumer_reset_password(request, token):

    context = {
        'token': token
    }

    try:
        rpwUserObj = ResetPasswordToken.objects.filter(token=token).first()

        if rpwUserObj is None:
            return HttpResponse('Password Reset Failed. Your password reset token has been expired or is no longer active.')

        else:
            if request.method == 'POST':
                userId = rpwUserObj.user_id
                newPassword = request.POST['nPassword']
                encPassword = make_password(newPassword)

                userObj = User.objects.get(id=userId)
                userObj.password = encPassword
                userObj.save()

                rpwTokenObj = ResetPasswordToken.objects.get(token=token)
                rpwTokenObj.delete()

                messages.success(
                    request, 'You have successfully updated your password.')

    except Exception as e:
        print(e)

    return render(request, 'consumer/reset-password.html', context)

### CONSUMER AUTHENTICATION ###
