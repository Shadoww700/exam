from django.shortcuts import render,redirect
from . import models
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required

User = get_user_model()


@login_required
def contacts(req):
    contacts = models.Contacts.objects.filter(user=req.user)
    return render(req,'contacts/contact_list.html',{'contacts':contacts})



@login_required
def create(req):
    contact = models.Contacts.objects.filter(user=req.user)
    if req.method == 'POST':
        user = req.user
        name = req.POST.get('name')
        phone_number = req.POST.get('phone_number')
        image = req.FILES.get('image')

        models.Contacts.objects.create(
        user = user,
        name=name,
        phone_number=phone_number,
        image=image
    )
        return redirect('contacts')
    return render(req,'contacts/contact_form.html',{'title':'Create','contact':contact})


@login_required
def edit(req,id):
    contact = models.Contacts.objects.get(id=id,user=req.user)
    if req.method =='POST':
        username = req.POST.get('username')
        phone_number = req.POST.get('phone_number')

        contact.username = username
        contact.phone_number = phone_number
        contact.save()
        return redirect('contacts')
    return render(req,'contacts/contact_form.html',{'title':'Update','contact':contact})


@login_required
def delete(req,id):
    contact = models.Contacts.objects.get(id=id,user=req.user)
    if req.method == 'POST':
        contact.delete()
        return redirect('contacts')
    return render(req,'contacts/delete.html')