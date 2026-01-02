from django.shortcuts import render
from rest_framework.generics import GenericAPIView
from rest_framework import mixins
from .models import Employee
from .serializers import EmployeeSerializer
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import TokenAuthentication

# Create your views here.
class EmployeeListCreateView(GenericAPIView,mixins.CreateModelMixin,mixins.ListModelMixin):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]
    
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    lookup_field = 'pk'

    def get(self,request):
        return self.list(request)
    
    def post(self,request):
        return self.create(request)
    
class EmployeeDetailView(GenericAPIView,mixins.UpdateModelMixin,mixins.DestroyModelMixin,mixins.RetrieveModelMixin):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    lookup_field = 'pk'

    def get(self,request,pk):
        return self.retrieve(request,pk=pk)
    
    def put(self,request,pk):
        return self.update(request,pk=pk)
    
    def delete(self,request,pk):
        return self.destroy(request, pk=pk)
    