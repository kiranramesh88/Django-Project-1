from django.shortcuts import render
from django.http.response import HttpResponse

# Create your views here.

def firstRequest(request):
    return HttpResponse("<h1>Request Hit</h1>")

def SecondResponse(request):
    return HttpResponse("<h1>Response Given</h1>")

def homeView(request):
    username="Kiran"
    technologies=["HTML","CSS","Javascript","Django","React"]
    return render(request,"home.html",{"uname":username,"data":technologies})
def courseView(request):
    courselist=[
        {"id":1,"title":"PYTHON FULL STACK","Technologies":"HTML,CSS,JS,Django","fee":25000},
        {"id":2,"title":"MERN STACK","Technologies":"HTML,CSS,React,Node,MongoDB,Express.js","fee":40000},
        {"id":3,"title":"ASP.NET FULL STACK","Technologies":"HTML,CSS,JS,C#,ASP.NET","fee":45000},
        {"id":4,"title":"TESTING","Technologies":"Automation,Manual,Java,Selenium,Playground","fee":20000}
    ]
    return render(request,"courses.html",{"data":courselist}) 
def addCourse(request):
    return render(request,"addcourse.html")
