from .models import Category

# In Django, a context processor is a function that adds extra variables into the context of all templates.

# Breaking it down:

# Normally, when you render a template in Django, you pass data from your views using a context dictionary.

# But what if you want some data to always be available in all templates, without having to pass it manually in every view?

# That’s where context processors come in.

# How a context processor works

# It’s just a Python function that takes a request object as input and returns a dictionary of data.

# Django automatically adds that dictionary to the template context.

def menu_links(request):
    links = Category.objects.all()
    return dict(links=links)