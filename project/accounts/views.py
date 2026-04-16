
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import get_user_model, authenticate,login as auth_login, logout
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.views.decorators.http import require_http_methods
from django.contrib.messages import get_messages
from .models import Profile

User = get_user_model()


@require_http_methods(["GET", "POST"])
def signup(request):
    # Clear old messages on fresh page load
    list(get_messages(request))

    if request.method == "GET":
        formdata = request.session.pop("signup_formdata", None)
        return render(request, "accounts/signup.html", {
            "formdata": formdata or {}
        })

    # -------------------------
    # Read Form Data
    # -------------------------
    first_name = (request.POST.get("first_name") or "").strip()
    last_name = (request.POST.get("last_name") or "").strip()
    email = (request.POST.get("email") or "").strip().lower()
    phone_number = (request.POST.get("phone_number") or "").strip()
    password1 = request.POST.get("password1") or ""
    password2 = request.POST.get("password2") or ""
    terms = request.POST.get("terms")

    # Preserve entered data on validation failure
    formdata = {
        "first_name": first_name,
        "last_name": last_name,
        "email": email,
        "phone_number": phone_number,
        "terms": bool(terms),
    }

    errors = []

    # -------------------------
    # Validation
    # -------------------------
    if not first_name:
        errors.append("First name is required.")

    if not last_name:
        errors.append("Last name is required.")

    if not email:
        errors.append("Email is required.")

    if not phone_number:
        errors.append("Phone number is required.")

    if not terms:
        errors.append("You must accept the terms and conditions.")

    if password1 != password2:
        errors.append("Passwords do not match.")

    if User.objects.filter(email=email).exists():
        errors.append("An account with this email already exists.")

    # Password validators
    if password1 and not errors:
        try:
            validate_password(password1)
        except ValidationError as e:
            errors.extend(e.messages)

    # -------------------------
    # Return Errors
    # -------------------------
    if errors:
        for error in errors:
            messages.error(request, error)

        request.session["signup_formdata"] = formdata
        return redirect("accounts:signup")

    # -------------------------
    # Create User
    # -------------------------
    user = User.objects.create_user(
        username=email,   # Using email as username
        email=email,
        password=password1,
        first_name=first_name,
        last_name=last_name,
        is_staff=False,
        is_superuser=False,
    )

    # -------------------------
    # Create Vendor Profile
    # -------------------------
    Profile.objects.create(
        user=user,
        phone_number=phone_number,
    )

    messages.success(request, " Account created successfully. Please log in.")
    return redirect("accounts:login")


@require_http_methods(["GET", "POST"])
def login(request):

    if request.method == "GET":
        formdata = request.session.pop("login_formdata", None)
        return render(request, "accounts/login.html", {
            "formdata": formdata or {}
        })

    email = (request.POST.get("email") or "").strip().lower()
    password = request.POST.get("password") or ""

    user = authenticate(request, username=email, password=password)

    if user is None and "@" in email:
        try:
            user_obj = User.objects.get(email__iexact=email)
            user = authenticate(request, username=user_obj.username, password=password)
        except User.DoesNotExist:
            user = None

    if user is None:
        messages.error(request, "Invalid email or password.")
        request.session["login_formdata"] = {"email": email}
        return redirect("accounts:login")

    auth_login(request, user)

    if user.is_staff:
        return redirect("/admin/")

    return redirect("dashboard:home")


def logout_view(request):
    list(get_messages(request))  # 🔥 clear old messages
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect("accounts:login")