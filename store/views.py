from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.response import Response

from store.models import Book
from store.serializers import BookSerializer

class BookListCreateView(APIView):

    def get(self,request,*args,**kwargs):

        qs = Book.objects.all()

        #qs => PYNT 

        serializer_instance = BookSerializer(qs,many=True)

        return Response(data=serializer_instance.data)
    
    def post(self,request,*args,**kwargs):

        form_data = request.data

        serilaizer_instance = BookSerializer(data = form_data)

        if serilaizer_instance.is_valid():

            cleaned_data = serilaizer_instance.validated_data

            Book.objects.create(**cleaned_data)

            return Response(data = serilaizer_instance.data)

        else:

            return Response(data=serilaizer_instance.errors)


