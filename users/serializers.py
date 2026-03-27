from rest_framework import serializers
from .models import User
from .models import Prediction

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model= User
        fields = '__all__'
    
class PredictionSerializer(serializers.Serializer):
    class Meta:
        model= Prediction
        fields= '__all__'
        read_only_fields= ['user']
    amount= serializers.FloatField()
    time= serializers.IntegerField()

class PredictionHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model= Prediction
        fields= '__all__'