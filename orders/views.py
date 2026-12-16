
from django.shortcuts import render, redirect
from .forms import CommissionRequestForm


def commission_create(request):

    if request.method == 'POST':
        form = CommissionRequestForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():
            form.save()
            return redirect('commission_success')

    else:
        form = CommissionRequestForm()

    context = {
        'form': form
    }

    return render(
        request,
        'orders/commission_form.html',
        context
    )


def commission_success(request):
    return render(
        request,
        'orders/commission_success.html'
    )
