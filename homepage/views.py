from django.shortcuts import render

# Create your views here.
def homepageview(request):
    template_name = "homepage/home.html"
    context = {}
    return render(request, template_name, context)

def software_development_view(request):
    template_name = "dropdown/sw.html"
    context = {}
    return render(request, template_name, context)

def board_design_view(request):
    template_name = "dropdown/bd.html"
    context = {}
    return render(request, template_name, context)

def iot_view(request):
    template_name = "dropdown/iot.html"
    context = {}
    return render(request, template_name, context)

def product_engineering_view(request):
    template_name = "dropdown/pe.html"
    context = {}
    return render(request, template_name, context)