from django.urls import path
from .views import (
    OrderListCreateAPIView,
    OrderStatusUpdateAPIView,
    OrderDetailAPIView,
    UserOrdersAPIView
)

urlpatterns = [
    path('orders/', OrderListCreateAPIView.as_view()),
    path('orders/<str:orderId>/', OrderDetailAPIView.as_view()),
    path('orders/<str:orderId>/status/', OrderStatusUpdateAPIView.as_view()),
    path('users/<int:userId>/orders/', UserOrdersAPIView.as_view()),
]
