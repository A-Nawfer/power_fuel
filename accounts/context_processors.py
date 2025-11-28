from .models import User
from fuelStations.models import FuelStation


def fs_admin_context(request):
    if 'fs_admin_session' in request.session:
        userId = User.objects.get(email=request.session['fs_admin_session']).pk
        fsObj = FuelStation.objects.get(user_id=userId)
        return {'fsObj': fsObj}

    else:
        return {}


def consumer_context(request):
    if 'consumer_session' in request.session:
        consumerObj = User.objects.get(email=request.session['consumer_session'])
        return {'consumerObj': consumerObj}

    else:
        return {}
