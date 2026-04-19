class CurrentUserQuerysetMixin:
	user_field = "created_by"

	def get_queryset(self):
		queryset = super().get_queryset()
		return queryset.filter(**{self.user_field: self.request.user})
