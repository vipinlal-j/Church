from rest_framework import serializers
from .models import Unit, House, HouseMember

class UnitSerializer(serializers.ModelSerializer):
    class Meta:
        model = Unit
        fields = '__all__'

class HouseSerializer(serializers.ModelSerializer):
    unit = UnitSerializer()  # Include unit details within house serialization
    
    class Meta:
        model = House
        fields = ['id','unit','house_name','father_name','mother_name']

class HouseMemberSerializer(serializers.ModelSerializer):
    house = HouseSerializer()  # Include house details within member serialization

    class Meta:
        model = HouseMember
        fields = ['id','unit', 'house', 'name', 'type', 'date_of_birth', 'date_of_baptism'] 