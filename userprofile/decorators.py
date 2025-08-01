from django.http import HttpResponseForbidden
from functools import wraps

def rol_required(rol):
    def decorator(view_func):
        @wraps(view_func)
        def _wrapped_view(request, *args, **kwargs):
            if not request.user.is_authenticated:
                return HttpResponseForbidden("No autorizado")

            if hasattr(request.user, 'rol') and request.user.rol == rol:
                return view_func(request, *args, **kwargs)
            else:
                #return HttpResponseForbidden("Acceso restringido a usuarios con rol: " + rol)
                return HttpResponseForbidden("Acceso restringido a usuarios")
        return _wrapped_view
    return decorator
