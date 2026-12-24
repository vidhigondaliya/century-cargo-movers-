from functools import wraps
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied


def staff_or_admin_required(view_func):
    """Allow access only to authenticated staff or superuser accounts."""

    @login_required
    @wraps(view_func)
    def _wrapped(request, *args, **kwargs):
        if not (request.user.is_staff or request.user.is_superuser):
            raise PermissionDenied('Staff or Administrator permissions are required.')
        return view_func(request, *args, **kwargs)

    return _wrapped
