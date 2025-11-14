from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from .throttling import PerFieldRateThrottle

class DemoAPI(APIView):
    permission_classes = [AllowAny]
    throttle_classes = [PerFieldRateThrottle]

    def post(self, request):
        return Response({"message": "Data received", "data": request.data})
