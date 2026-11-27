from django.http import HttpResponse
from django.shortcuts import render, redirect
from .forms import UserForm
from Service.models import service
# render may request krni hti hy aur 'return render request' may apni file ka naam likhna hta hy jisko render krna hta hy.
def homePage(request):

    return render(request, "index.html")

def modelsData(request):
    
    servicesData=service.objects.all()
    return render(request, "modelsData.html", {'servicesData': servicesData})

#pass data from views.py to html file using dictionary
# def homePage(request):
#     # 'data' variable ka naam hy, ya koi bhi rkh skty hyn.
#     data = {
#         'title': 'Home New',
#         'bdata': 'This is the Home page of our website.',
#         # 'name': 'Wasi',
#         # 'age': 24,
#         # 'city': 'Lahore',
#     }
#     return render(request, "index.html", data)
# 'return render request' k andr hm ny us file ka naam(index.html) likhna hy jisko data bhjna hy aur variable(data) ka naam likhna hy jisme data store hy.

def homePage(request):
    data = {
        'title': 'Home New Page',
        'clist': ['Python', 'Django', 'JavaScript', 'HTML', 'CSS'],
        'numbers': [10, 20, 30, 40, 50],
        'student': [
            {
                'name': 'Wasi',
                'age': 24,
                'city': 'Lahore'
            }
        ]
            
        }
    
    return render(request, "index.html", data)
# making function that name is aboutUs and then we make a url for it in urls.py
def aboutUs(request):
    return HttpResponse("<b>This is the About us page of our website.</b>")

def course(request):
    return HttpResponse("This is the Course page of our website.")

def courseDetails(request, course_id):
    return HttpResponse("This is the Course Details page of our website.")


# GET METHOD
# def userForm(request):
#     finalans = 0
#     try:
#         #  n1 hm ny 1 variable le liya aur phir get method se us variable may user ka input store kr diya   
#         # num1 hm ny user ki value ka name rkha hy html file may
#         n1=int(request.GET['num1'])          
#         n2=int(request.GET['num2'])
#         finalans = n1+n2
#     except:
#         finalans = 0
#     # yahn hm 'output' aik key hy jiski value finalans hy jis may fianlanswer store hy aur hm 'output' key ko html page pr bhj rhy hyn jahn yay finalans ki value print krwa dega 
#     return render(request, "userform.html", {'output': finalans})   



# def userForm(request):
#     # GET & POST METHOD may variable aur dictionary ko zero se define krna hta hy jisse k agr user ne koi value na di ho tou error na aye.
#     finalans = 0
#     data = { }
#     try:
#         if request.method == 'POST':
#             n1=int(request.POST['num1'])          
#             n2=int(request.POST['num2'])
#             finalans = n1+n2 
#         # data is a dictionary in which contains key & values  
#         data = {
#             'n1': n1,
#             'n2': n2,
#             'output': finalans
#         } 
#         # return redirect("aboutUs")  # redirect to aboutUs page after form submission
#         # One Way
#         # return redirect("thankyou")  # redirect to thankyou page after form submission
#         # 2nd Way
#         url="/thankyou?output={}".format(finalans)       # ya line yd krny wali hy.
#         return redirect(url)  # redirect to thankyou page after form submission
        
#     except:
#           pass      
#     return render(request, "userform.html", data)


def thankyou(request):
    if request.method == 'GET':
        output = request.GET.get('output',)  # Get the output value from the query parameters
    return render(request, "thankyou.html", {'output': output})  # Pass the output value to the template


def userForm(request):
    # GET & POST METHOD may variable aur dictionary ko zero se define krna hta hy jisse k agr user ne koi value na di ho tou error na aye.
    finalans = 0
    fn=UserForm()
    data = {'form': fn}
    try:
        if request.method == 'POST':
            n1=int(request.POST['num1'])          
            n2=int(request.POST['num2'])
            finalans = n1+n2 
        # data is a dictionary in which contains key & values  
        data = {
            'form': fn,
            'output': finalans
        }   
    except:
          pass      
    return render(request, "userform.html", data)

def calculator(request):
    finalans=''
    n1=''
    n2=''

    try:
        if request.method=="POST":
            n1=eval(request.POST.get('num1'))
            n2=eval(request.POST.get('num2'))
            opr=request.POST.get('opr')
            
            n1=float(n1)
            n2=float(n2)
            
            if opr=="+":
                finalans=n1+n2;
            elif opr=="-":
                finalans=n1-n2;
            elif opr=="*":
                finalans=n1*n2;
            elif opr=="/":
                finalans=n1/n2;
                
    except:
        finalans="Invalid Opr..."
            
    return render(request, "calculator.html", {'n1':n1,'n2':n2,'finalans':finalans})

def saveevenodd(request):
    c=''
    # Manaul Form Validation
    if request.method=="POST":
        if request.POST.get('num1')=="":
            return render(request, "evenodd.html", {'error':True})
        
        n=eval(request.POST.get('num1'))
        if n%2==0:
           c="Even Number"
        else:
          c="Odd Number"
    return render(request, "evenodd.html", {'c':c})
