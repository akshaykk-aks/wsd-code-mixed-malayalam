from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from .pipeline import run_pipeline
# Create your views here.
from .ambiguity_detector import detect_ambiguous_words

from django.contrib.auth.models import User,Group

def pred(request):
    return render(request,'index.html')


def pred_post(request):
    Sentence=request.POST['Sentence'].lower()
    aws = detect_ambiguous_words(Sentence)
    res = translate_to_malayalam(Sentence)
    print(res)
    res = translate_to_eng(res)
    print(res)
    st=True
    for i in aws:
        if i not in res:
            res1=Sentence.split(' ')

            for j in range(len(res1)):
                if res1[j]==i:
                    res=res.split(' ')
                    res.insert(j, i)
                    print(res)
                    print("=============",i,j)
                    res=' '.join(res)
                    break
    result=run_pipeline(res)
    print(result)
    return render(request, 'index.html',{'res':result})


try:
    from googletrans import Translator
except ImportError:
    Translator = None


def translate_to_malayalam(txt):
    if Translator is None:
        return txt

    translator = Translator()
    translated = translator.translate(txt, src='en', dest='ml')

    print("Original Text (English):", txt)
    print("Translated Text (Malayalam):", translated.text)
    return translated.text


def translate_to_eng(txt):
    if Translator is None:
        return txt

    translator = Translator()
    print("=================")
    print(txt)

    translated = translator.translate(txt, src='ml', dest='en')

    print("Original Text (Malayalam):", txt)
    print("Translated Text (English):", translated.text)
    return translated.text


def login_get(request):
    return render(request,'login.html')

def login_post(request):
    username=request.POST['username']
    password=request.POST['password']
    user=authenticate(username=username,password=password)
    if user is not None:
        if user.groups.filter(name="user").exists():
            login(request,user)
            return redirect('/pred')

        else:
            return redirect('/login_get')
    else:
        return redirect('/login_get')



def register_get(request):
    return render(request,'register.html')


def register_post(request):
    try:
        username=request.POST['username']
        password=request.POST['password']
        name=request.POST['name']
        email=request.POST['email']

        obj=User.objects.create_user(username=username,password=password,email=email,first_name=name)
        obj.save()
        obj.groups.add(Group.objects.get(name="user"))
        login(request, obj)
        return redirect('/pred')
    except:
        return render(request, 'register.html',{"data":"na"})



