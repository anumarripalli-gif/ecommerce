
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from bson import ObjectId
from bson.errors import InvalidId

from .db import orders_collection

class OrderListCreateAPIView(APIView):

    # CREATE ORDER
    def post(self, request):
        order = {
            "user_id": request.data.get("user_id"),
            "product": request.data.get("product"),
            "amount": request.data.get("amount"),
            "status": "CREATED"
        }

        if not order["user_id"] or not order["product"] or not order["amount"]:
            return Response(
                {"error": "user_id, product, amount are required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        result = orders_collection.insert_one(order)

        order["_id"] = str(result.inserted_id)
        return Response(order, status=status.HTTP_201_CREATED)

    # LIST ORDERS
    def get(self, request):
        orders = list(orders_collection.find())

        for order in orders:
            order["_id"] = str(order["_id"])

        return Response(orders, status=status.HTTP_200_OK)


class OrderStatusUpdateAPIView(APIView):

    def patch(self, request, orderId):
        new_status = request.data.get("status")

        if not new_status:
            return Response(
                {"error": "status is required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        result = orders_collection.update_one(
            {"_id": ObjectId(orderId)},
            {"$set": {"status": new_status}}
        )

        if result.matched_count == 0:
            return Response(
                {"error": "Order not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        return Response(
            {"message": "Order status updated"},
            status=status.HTTP_200_OK
        )


class OrderDetailAPIView(APIView):

    def get(self, request, orderId):
        try:
            order = orders_collection.find_one(
                {"_id": ObjectId(orderId)}
            )
        except InvalidId:
            return Response(
                {"error": "Invalid order ID"},
                status=status.HTTP_400_BAD_REQUEST
            )

        if not order:
            return Response(
                {"error": "Order not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        order["_id"] = str(order["_id"])
        return Response(order, status=status.HTTP_200_OK)


class UserOrdersAPIView(APIView):

    def get(self, request, userId):
        orders = list(
            orders_collection.find({"user_id": userId})
        )

        if not orders:
            return Response(
                {"message": "No orders found for this user"},
                status=status.HTTP_404_NOT_FOUND
            )


        for order in orders:
            order["_id"] = str(order["_id"])

        return Response(orders, status=status.HTTP_200_OK)