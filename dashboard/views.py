from django.shortcuts import redirect, render
from django.contrib.auth.decorators import login_required
from userprofile.decorators import rol_required

@login_required
def dashboard_view(request):
    user = request.user
    if user.rol == 'Administrativo':
        return redirect('dashboard_admin')
    elif user.rol == 'Docente':
        return redirect('dashboard_docente')
    elif user.rol == 'Estudiante':
        return redirect('dashboard_estudiante')
    else:
        return redirect('login')
    
@rol_required('Administrativo')
def dashboard_admin(request):
    # lógica para administrativo
    return render(request, 'dashboard/admin.html')

@rol_required('Docente')
def dashboard_docente(request):
    # lógica para docente
    return render(request, 'dashboard/docente.html')

@rol_required('Estudiante')
def dashboard_estudiante(request):
    # lógica para estudiante
    return render(request, 'dashboard/estudiante.html')

