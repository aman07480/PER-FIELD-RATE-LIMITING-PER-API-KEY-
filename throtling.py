from rest_framework.throttling import BaseThrottle
from rest_framework.exceptions import Throttled
from .models import APIKey

class PerFieldRateThrottle(BaseThrottle):
    def allow_request(self, request, view):
        api_key = request.headers.get("X-API-KEY")

        if not api_key:
            raise Throttled(detail="API Key missing")

        try:
            key_obj = APIKey.objects.get(key=api_key)
        except APIKey.DoesNotExist:
            raise Throttled(detail="Invalid API Key")

        key_obj.reset_if_needed()

        # -------- TOTAL DAILY LIMIT ----------
        if key_obj.used_today >= key_obj.daily_quota:
            raise Throttled(detail="Daily quota exceeded")

        # -------- PER FIELD LIMIT ----------
        if "email" in request.data:  
            if key_obj.field_usage >= key_obj.field_quota:
                raise Throttled(detail="Field quota exceeded (email)")

        # Update counts
        key_obj.used_today += 1
        if "email" in request.data:
            key_obj.field_usage += 1

        key_obj.save()
        return True
