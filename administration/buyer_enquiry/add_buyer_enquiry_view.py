from django.shortcuts import render, redirect 
from administration.buyer_enquiry.forms import BuyerEnquiryForm
from django.contrib.auth.decorators import login_required
from user_auth.models import Administration
from django.contrib import messages

@login_required(login_url='admin_login')
def create_buyer_enquiry(request): 
    try:
        administer_user = Administration.objects.get(user=request.user)
    except Administration.DoesNotExist:
        messages.error(request, 'Administer user not found.')
        return redirect('admin_login')
    if request.method == 'POST':
        form = BuyerEnquiryForm(request.POST)
        if form.is_valid():
            try:
                buyer_enquiry = form.save(commit=False)
                buyer_enquiry.administration = administer_user
                buyer_enquiry.save()
                form.save_m2m()
                messages.success(request, 'Buyer enquiry created successfully!')
                return redirect('create_buyer_enquiry')  
            except Exception as e:
                messages.error(request, f'Error creating buyer enquiry: {str(e)}')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = BuyerEnquiryForm()
    context = {
        'form': form,
        'title': 'Add New Buyer Enquiry',
    }
    return render(request, 'buyer/buyer_enquiry/create_buyer_enquiry.html',context )
 