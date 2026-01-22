from django.urls import path
from .views import AdvocateSortAPIView

urlpatterns = [
    path('advocates/', AdvocateSortAPIView.as_view(), name='advocate-sort'),
]
