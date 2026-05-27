from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    template = "<html>"\
                "this is your first date"\
                "</html>"
    # Return the template as content argument in HTTP response
    return HttpResponse(content=template)


from datetime import date

# Create your views here.
def get_date(request):
    today = date.today()
    template = "<html>"\
                "Today's date is {}"\
                "</html>".format(today)
    return HttpResponse(content=template)