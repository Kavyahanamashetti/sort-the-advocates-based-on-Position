
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Q
from .models import Advocate
from .serializers import AdvocateSerializer

class AdvocateSortAPIView(APIView):
    def get(self, request):
        """
        Sort and filter advocates API endpoint.
        
        Query Parameters:
        - sort_by: Field to sort by (position, successful_rate, experience, rating, name)
        - order: Sort order (asc or desc, default: desc)
        - position: Filter by position (Junior or Senior)
        - min_rate: Minimum successful rate (0-100)
        - max_rate: Maximum successful rate (0-100)
        - min_exp: Minimum years of experience
        - max_exp: Maximum years of experience
        - search: Search by name
        
        Examples:
        /api/advocates/?sort_by=successful_rate&order=desc
        /api/advocates/?sort_by=experience&order=asc&position=Senior
        /api/advocates/?sort_by=rating&min_rate=75&max_rate=100
        /api/advocates/?search=John&sort_by=successful_rate
        """

        sort_by = request.GET.get('sort_by', 'successful_rate')
        order = request.GET.get('order', 'desc')
        
        allowed_fields = ['position', 'successful_rate', 'experience', 'rating', 'name']

        if sort_by not in allowed_fields:
            return Response(
                {"error": f"Invalid sort field. Allowed fields: {', '.join(allowed_fields)}"},
                status=status.HTTP_400_BAD_REQUEST
            )

        if order not in ['asc', 'desc']:
            return Response(
                {"error": "Invalid order. Use 'asc' or 'desc'"},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Start with all advocates
        advocates = Advocate.objects.all()
        
        # Apply filters
        filters = Q()
        
        # Filter by position
        position = request.GET.get('position')
        if position and position in ['Junior', 'Senior']:
            filters &= Q(position=position)
        
        # Filter by successful rate range
        try:
            min_rate = request.GET.get('min_rate')
            if min_rate:
                filters &= Q(successful_rate__gte=float(min_rate))
            
            max_rate = request.GET.get('max_rate')
            if max_rate:
                filters &= Q(successful_rate__lte=float(max_rate))
        except ValueError:
            return Response(
                {"error": "min_rate and max_rate must be valid numbers"},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Filter by experience range
        try:
            min_exp = request.GET.get('min_exp')
            if min_exp:
                filters &= Q(experience__gte=int(min_exp))
            
            max_exp = request.GET.get('max_exp')
            if max_exp:
                filters &= Q(experience__lte=int(max_exp))
        except ValueError:
            return Response(
                {"error": "min_exp and max_exp must be valid integers"},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Search by name
        search = request.GET.get('search')
        if search:
            filters &= Q(name__icontains=search)
        
        advocates = advocates.filter(filters)
        
        # Apply sorting
        if order == 'desc':
            sort_by = '-' + sort_by
        
        advocates = advocates.order_by(sort_by)
        serializer = AdvocateSerializer(advocates, many=True)

        return Response({
            "count": advocates.count(),
            "results": serializer.data
        }, status=status.HTTP_200_OK)

