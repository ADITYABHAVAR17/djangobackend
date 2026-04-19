from django.urls import path

from apps.mappings.views import (
	PatientDoctorMappingDetailActionAPIView,
	PatientDoctorMappingListCreateAPIView,
)

urlpatterns = [
	path("", PatientDoctorMappingListCreateAPIView.as_view(), name="mapping-list-create"),
	path(
		"<int:lookup_id>/",
		PatientDoctorMappingDetailActionAPIView.as_view(),
		name="mapping-detail-action",
	),
]
