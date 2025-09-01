from django.shortcuts import render

# Create your views here.
def aboutus_view(request):
    template_name = 'aboutus/aboutus.html'
    context = {}
    return render(request, template_name, context)

 