from django.urls import path
from .views import persondetailslist,marksdetailslist,persondetails,marksdetails,UserCreate
from rest_framework_simplejwt.views import TokenObtainPairView,TokenRefreshView

urlpatterns = [
    path('register/',UserCreate.as_view(),name='create-user'),
    path('token/',TokenObtainPairView.as_view(),name='get-token'),
    path('refresh/',TokenRefreshView.as_view(),name='refresh-token'),
    path('persondetails/',persondetailslist.as_view(),name='person-details'),
    path('person/<int:pk>',persondetails.as_view(),name='persons-id'),
    path('marks/',marksdetailslist.as_view(),name='marks-details'),
    path('marks/<int:pk>',marksdetails.as_view(),name='marks-id'),
]
