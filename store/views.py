from rest_framework import generics
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Customer, Order, OrderItem
from .serializers import OrderSerializer


@api_view(['GET'])
def health_check(request):
    return Response({'status': 'ok'})


class OrderListView(generics.ListAPIView):
    serializer_class = OrderSerializer

    def get_queryset(self):
        return Order.objects.select_related('customer').all().order_by('-id')


class CustomerReportSummaryView(APIView):
    def get(self, request):
        report = []
        customers = Customer.objects.all()
        for customer in customers:
            orders = Order.objects.filter(customer=customer)
            total_orders = orders.count()
            total_revenue = 0
            product_names = set()

            for order in orders:
                total_revenue += float(order.amount)
                items = OrderItem.objects.filter(order=order)
                for item in items:
                    product_names.add(item.product_name)

            report.append({
                'customer_id': customer.id,
                'customer_name': customer.name,
                'total_orders': total_orders,
                'total_revenue': round(total_revenue, 2),
                'products_purchased': sorted(list(product_names)),
            })

        return Response(report)
