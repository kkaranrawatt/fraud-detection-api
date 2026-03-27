import joblib
import os
from django.shortcuts import render
from django.http import HttpResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
#from .models import User
from django.contrib.auth.models import User
from .models import Prediction
from .serializers import UserSerializer
from .serializers import PredictionSerializer
from .serializers import PredictionHistorySerializer
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import permission_classes


BASE_DIR= os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
model_path= os.path.join(BASE_DIR, 'fraud_model.pkl')

model= joblib.load(model_path)


def home(request):
    return HttpResponse("Hello Karan!! Welcome to the Fraud Detection System!")

@api_view(['GET', 'POST'])
def get_users(request):
    if request.method== 'GET':
        users= User.objects.all()
        serializer= UserSerializer(users, many=True)
        return Response(serializer.data)
    elif request.method== 'POST':
        serializer= UserSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
@api_view(['PUT','PATCH'])
def update_user(request, id):
    try:
        user=User.objects.get(id=id)
    except User.DoesNotExist:
        return Response({'error': 'User not found'}, status=404)
    
    serializer = UserSerializer(user, data=request.data, partial=True)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    
    return Response(serializer.errors, status=404)

@api_view(['DELETE'])
def delete_user(request, id):

    try:
        user=User.objects.get(id=id)
    except User.DoesNotExist:
        return Response({'error': 'User not found'}, status=404)
    
    user.delete()
    return Response({'message': 'User deleted successfully'})

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def predict_fraud(request):

    serializer = PredictionSerializer(data=request.data)

    if serializer.is_valid():
        data = serializer.validated_data

        try:
            amount = float(data['amount'])
            time = float(data['time'])

            print("INPUT:", amount, time)

            input_data = [[amount, time]]

            prediction = model.predict(input_data)

            result = bool(prediction[0])

            Prediction.objects.create(
                user=request.user,
                amount=amount,
                time=time,
                result=result
            )

            return Response({
                'success': True,
                'prediction': result
            })

        except Exception as e:
            print("ERROR:", str(e))  # VERY IMPORTANT
            return Response({'error': str(e)}, status=500)

    return Response(serializer.errors, status=400)



@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_predictions(request):
    predictions = Prediction.objects.filter(user=request.user)
    serializer = PredictionSerializer(predictions, many=True)
    return Response(serializer.data)
    #data= Prediction.objects.all().order_by('-created_at')
    #serializer= PredictionHistorySerializer(data, many=True)
    #return Response({
    #    'success':True,
    #    'data': serializer.data
    #})
# Create your views here.
