from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Customers
from .serializers import CustomersSerializer
from playground.models import Order 
from .utils.shipping import track_order


@api_view(['GET', 'POST'])
def customers(request):
    if request.method == 'GET':
        data = Customers.objects.all()
        serializer = CustomersSerializer(data, many=True)
        return Response(serializer.data)

    if request.method == 'POST':
        serializer = CustomersSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)


@api_view(['GET'])
def track_order_api(request, order_id):
    try:
        order = Order.objects.get(id=order_id)
    except Order.DoesNotExist:
        return Response({"error": "Order not found"}, status=404)

    api_response = track_order(order.awb_number)

    # Extract fields from shipping API response
    order.status = api_response["data"]["status"]
    order.last_location = api_response["data"]["last_location"]
    order.expected_delivery = api_response["data"]["expected_delivery"]
    order.save()

    return Response({
        "order_id": order.id,
        "awb_number": order.awb_number,
        "status": order.status,
        "location": order.last_location,
        "expected_delivery": order.expected_delivery
    })