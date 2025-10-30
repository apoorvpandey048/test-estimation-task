from django.urls import path
from .views import UnitListView, VisitCreateView

urlpatterns = [
    path('units/', UnitListView.as_view(), name='unit-list'),
    path('visits/', VisitCreateView.as_view(), name='visit-create'),
]
