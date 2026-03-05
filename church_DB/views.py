from django.shortcuts import render
from django.http import JsonResponse
from rest_framework import viewsets
from .models import Unit, House, HouseMember
from .serializers import UnitSerializer, HouseSerializer, HouseMemberSerializer
from django.shortcuts import get_object_or_404

class UnitViewSet(viewsets.ModelViewSet):
    queryset = Unit.objects.all()
    serializer_class = UnitSerializer

class HouseViewSet(viewsets.ModelViewSet):
    queryset = House.objects.all()
    serializer_class = HouseSerializer
    filter_fields = ['house_name']  # Allow filtering by house_name

class HouseMemberViewSet(viewsets.ModelViewSet):
    queryset = HouseMember.objects.all() 
    serializer_class = HouseMemberSerializer 


def get_houses(request):
    unit_id = request.GET.get('unit_id')
    if not unit_id:
        return JsonResponse({"houses": []}, status=400)

    # Fetch houses filtered by unit_id, including the owner name
    houses = House.objects.filter(unit_id=unit_id).values('id', 'house_name', 'father_name')

    return JsonResponse({"houses": list(houses)})


def get_house_details(request):
    house_id = request.GET.get('house_id')
    try:
        # Fetch the house object
        house = get_object_or_404(House, id=house_id)

        # Fetch related HouseMember objects for nephew's father and mother
        nephew_fathers = HouseMember.objects.filter(house=house, type='Son').values('id', 'name')
        nephew_mothers = HouseMember.objects.filter(house=house, type='Daughter').values('id', 'name')

        # Get family members (father, mother, grandfather, grandmother)
        father = list(nephew_fathers)   # Assuming you want the first "Son" member
        mother = list(nephew_mothers)   # Assuming you want the first "Daughter" member
        grandfather = house.father_name if house.father_name else None
        grandmother = house.mother_name if house.mother_name else None

        # Prepare the results
        results = {
            'father': father if father else None,
            'mother': mother if mother else None,
            'grandfather': {'id': house.id, 'name': grandfather} if grandfather else None,
            'grandmother': {'id': house.id, 'name': grandmother} if grandmother else None,
        }

        # Return the JSON response with the results
        return JsonResponse({'results': results})

    except Exception as e:
        # Return an error response with exception message for debugging
        return JsonResponse({'error': str(e)}, status=500)
