import math
import requests

from django.shortcuts import render
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST

from .services import find_nearby_services


@login_required(login_url='login')
def nearby_services(request):
    return render(
        request,
        'nearby/nearby_services.html'
    )


@login_required(login_url='login')
@require_POST
def search_services(request):

    try:
        latitude = float(request.POST.get('latitude', ''))
        longitude = float(request.POST.get('longitude', ''))

        category = request.POST.get('category', 'all')
        keyword = request.POST.get('keyword', '').strip().lower()

        if not math.isfinite(latitude) or not math.isfinite(longitude):
            return JsonResponse({
                'error': 'Invalid location.'
            }, status=400)

        if not -90 <= latitude <= 90:
            return JsonResponse({
                'error': 'Invalid latitude.'
            }, status=400)

        if not -180 <= longitude <= 180:
            return JsonResponse({
                'error': 'Invalid longitude.'
            }, status=400)

        allowed_categories = [
            'all',
            'hospital',
            'police',
            'pharmacy'
        ]

        if category not in allowed_categories:
            return JsonResponse({
                'error': 'Invalid service category.'
            }, status=400)

        services = find_nearby_services(
            latitude,
            longitude,
            category,
            radius=5000
        )

        if keyword:
            services = [
                service for service in services
                if keyword in service['name'].lower()
                or keyword in service['category'].lower()
                or keyword in service['address'].lower()
            ]

        return JsonResponse({
            'success': True,
            'count': len(services),
            'services': services
        })

    except requests.RequestException as error:

        print("OVERPASS API ERROR:", type(error).__name__)

        if error.response is not None:
            print("HTTP STATUS:", error.response.status_code)

        return JsonResponse({
            'error': 'Emergency service data is temporarily unavailable.'
        }, status=503)

    except (ValueError, TypeError):

        return JsonResponse({
            'error': 'Please provide valid location coordinates.'
        }, status=400)