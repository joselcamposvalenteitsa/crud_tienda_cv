from django.shortcuts import render, redirect, get_object_or_404
from .forms import ProductosForm, RegistroForm
from .models import Productos

from django.http import HttpResponse
from reportlab.lib.pagesizes import letter, landscape
from reportlab.pdfgen import canvas
import datetime
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from django.db.models import Q

# Create your views here.
 
@login_required
def create_producto(request):
    if request.method == 'POST':
        form = ProductosForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('producto_list')
    else:
        form = ProductosForm()
    return render(request, 'productos/productos_form.html', {'form': form})
 
def producto_list(request):
    query = request.GET.get("q")
    if query:
        productos = Productos.objects.filter(
            Q(nombre__icontains=query) | Q(fabricante__icontains=query)
        )
    else:
        productos = Productos.objects.all()
    return render(request, 'productos/producto_list.html', {'productos': productos})

@login_required
def delete_producto(request, pk):
    producto = get_object_or_404(Productos, pk=pk)
    if request.method=='POST':
        producto.delete()
        return redirect('producto_list')
    return render(request, 'productos/producto_confirm_delete.html', {'producto':producto})

@login_required
def update_producto(request, pk):
    producto = get_object_or_404(Productos, pk=pk)
    if request.method=='POST':
        form = ProductosForm(request.POST, instance=producto)
        if form.is_valid():
            form.save()
            return redirect('producto_list')
    else:
        form = ProductosForm(instance=producto)
    return render(request, 'productos/productos_form.html',{'form':form, 'producto':producto})

def generar_pdf_producto(request):
    response = HttpResponse(content_type= 'application/pdf')
    response['Content-Disposition'] = 'inline; filename= "destinos.pdf"'
    pdf = canvas.Canvas(response, pagesize=letter)
    pdf.setTitle("Reporte de destinos")

    width, height = letter
    texto ="Lista de Productos"
    pdf.drawString(100, height-40, texto)

    # Encabezados de la tabla
    encabezados = ["Nombre","Fabricante","Fecha de Adq."]
    x_inicial = 100
    y = height - 80
    for i, encabezado in enumerate(encabezados):
        pdf.drawString(x_inicial+i * 150, y, encabezado)

    y-=10
    pdf.line(100, y, width-100, y)

    y-=20

    query = request.GET.get("q")
    if query:
        productos = Productos.objects.filter(
            Q(nombre__icontains=query) | Q(fabricante__icontains=query)
            )
    else:
        productos = Productos.objects.all()
    for producto in productos:
        pdf.drawString(100, y, producto.nombre)
        pdf.drawString(250, y, producto.fabricante)
        pdf.drawString(400, y, producto.fecha_adq.strftime("%d-%m-%Y"))

        y-=15

    fecha_generacion = datetime.date.today().strftime("%d-%m-%Y")
    pdf.drawString(30,20, f"Fecha de generación: {fecha_generacion}")
    
    pdf.showPage()
    pdf.save()
    return response

def register(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = RegistroForm()

    return render(request, 'registration/register.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

def index(request):
    return render(request,"productos/index.html")