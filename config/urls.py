from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/auth/", include("apps.users.urls")),
    path("api/chat/", include("apps.chat.urls")),
    
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),
]




# {
#     "refresh": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3OTMzNTA0MSwiaWF0IjoxNzc5MjQ4NjQxLCJqdGkiOiI5M2ZhMzJlNDMzZTQ0Y2IzYWI1Y2Y0ZjA4NjAzODA1MSIsInVzZXJfaWQiOiIyIn0.tgHirnxm4gEkRJfaMP0SFpeg2EzFWvBn1eXzb7OBDxM",
#     "access": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzc5MjQ4OTQxLCJpYXQiOjE3NzkyNDg2NDIsImp0aSI6IjIwOGU2NDI1NTIzMDRiYjU5NjNjNTBiYzgxNmJiMmFkIiwidXNlcl9pZCI6IjIifQ.HQePwRMmKiv9h7BroFwWnBCut4BK_vdtaZTVy4-IRZg"
# }