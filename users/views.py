from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm

# Create your views here.

def register(request):
    """Register a new user."""
    if request.method != 'POST':
           # Display blank registration form.
        form = UserCreationForm()
    else:
        # Process completed form.
        form = UserCreationForm(data=request.POST)
        for field in form.fields.values():
            field.widget.attrs.update({
                'style': 'width:100%; padding:11px 14px; border:1.5px solid #d0ddd0; border-radius:10px; font-size:13px; font-family:Poppins,sans-serif; background:#f7faf7; color:#1a2e1a; outline:none;'
                })
    #username has the appropriate characters, the passwords match, 
    # and the user isn’t trying to do anything malicious in their submission
        if form.is_valid():
        #The save() method returns the newly created user object, 
        # which we assign to new_user.
            new_user = form.save()
        # Log the user in and then redirect to home page.
            login(request, new_user)
            return redirect('FeedApp:index')

# Display a blank or invalid form.
    context = {'form': form}
    return render(request, 'registration/register.html', context)
