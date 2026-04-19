from common.permissions import IsOwner


class IsPatientOwner(IsOwner):
	owner_field = "created_by"
