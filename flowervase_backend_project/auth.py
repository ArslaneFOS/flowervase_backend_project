from ninja.security import APIKeyHeader
from django.conf import settings

class AppTokenAuth(APIKeyHeader):
    param_name = "X-App-Token"

    def authenticate(self, request, key):
        return key == settings.API_TOKEN