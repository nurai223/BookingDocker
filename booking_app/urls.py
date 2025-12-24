from .views import (UserProfileListAPIView, UserProfileDetailAPIView,
                    CityListAPIView,
                    HotelListAPIView,HotelDetailAPIView, RoomListAPIView,RoomDetailAPIView,
                    BookingViewSet, ReviewViewSet, CityDetailAPIView,
                    RegisterView,LoginView,LogoutView)
from rest_framework import routers
from django.urls import path, include

router = routers.SimpleRouter()
router.register(r'booking/',BookingViewSet)
router.register(r'review/',ReviewViewSet)

urlpatterns = [
    path('',include(router.urls)),
    path('users/',UserProfileListAPIView.as_view(), name='user_list'),
    path('users/<int:pk>/', UserProfileDetailAPIView.as_view(), name='user_detail'),
    path('city/', CityListAPIView.as_view(), name='city_list'),
    path('city/<int:pk>/',CityDetailAPIView.as_view(), name='city_detail'),
    path('hotel/',HotelListAPIView.as_view(),name='hotel_list'),
    path('hotel/<int:pk>/',HotelDetailAPIView.as_view(),name='hotel_detail'),
    path('room/',RoomListAPIView.as_view(), name='room_list'),
    path('room/<int:pk>/',RoomDetailAPIView.as_view(), name='room_detail'),
    path('register/',RegisterView.as_view(),name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout')


]


