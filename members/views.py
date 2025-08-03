from django.shortcuts import render #by default
from django.http import HttpResponse   # for http responses
from django.template import loader  # for loading templates
from .models import Member

# Create your views here.
def members(request):
    mymembers = Member.objects.all().values()
    template = loader.get_template('all_members.html')  # Load the template
    context = { # the use of context is to pass data to the template
        'mynumbers': mymembers,  # Pass the members data to the template
    }
    return HttpResponse(template.render(context, request))  # Render the template with context and return the response
    # template = loader.get_template('index.html')  # Load the template
    # return HttpResponse(template.render())  # Render the template and return the response

def details(request,id):
    mymembers = Member.objects.get(id=id)  # Get the member by id
    template = loader.get_template('all_details.html')  # Load the template
    context = {
        'mynumbers': mymembers,  # Pass the member data to the template
    }
    return HttpResponse(template.render(context,request))

def main(request):
    template = loader.get_template('main.html') # Load the template
    return HttpResponse(template.render()) # Render the template and return the response

def testing(request):
    members = Member.objects.all().values()
    template = loader.get_template('template.html')  # Load the template
    context = {
        'members': members,  # Pass the members data to the template
    }
    return HttpResponse(template.render(context, request))  # Render the template with context and return the response