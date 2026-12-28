from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import TrustedContact
from .forms import TrustedContactForm


# Display contacts
@login_required(login_url='login')
def contact_list(request):

    contacts = TrustedContact.objects.filter(
        user=request.user
    ).order_by('-is_primary', 'name')

    return render(
        request,
        'contacts/contact_list.html',
        {'contacts': contacts}
    )


# Add contact
@login_required(login_url='login')
def contact_create(request):

    if request.method == 'POST':

        form = TrustedContactForm(request.POST)

        if form.is_valid():

            contact = form.save(commit=False)

            contact.user = request.user

            contact.save()

            messages.success(
                request,
                'Trusted contact added successfully.'
            )

            return redirect('contacts:contact_list')

    else:

        form = TrustedContactForm()

    return render(
        request,
        'contacts/contact_form.html',
        {
            'form': form,
            'page_title': 'Add Trusted Contact'
        }
    )


# Edit contact
@login_required(login_url='login')
def contact_update(request, pk):

    contact = get_object_or_404(
        TrustedContact,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':

        form = TrustedContactForm(
            request.POST,
            instance=contact
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Trusted contact updated successfully.'
            )

            return redirect('contacts:contact_list')

    else:

        form = TrustedContactForm(instance=contact)

    return render(
        request,
        'contacts/contact_form.html',
        {
            'form': form,
            'page_title': 'Edit Trusted Contact'
        }
    )


# Delete contact
@login_required(login_url='login')
def contact_delete(request, pk):

    contact = get_object_or_404(
        TrustedContact,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':

        contact.delete()

        messages.success(
            request,
            'Trusted contact deleted successfully.'
        )

        return redirect('contacts:contact_list')

    return render(
        request,
        'contacts/contact_confirm_delete.html',
        {'contact': contact}
    )