from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import BusinessListing


@login_required
def dashboard(request):

    listings = BusinessListing.objects.filter(vendor=request.user).order_by("-created_at")

    context = {
        "listings": listings,
        "pending_count": listings.filter(status="pending").count(),
        "approved_count": listings.filter(status="approved").count(),
        "rejected_count": listings.filter(status="rejected").count(),
    }

    return render(request, "dashboard/dashboard.html", context)

# Function to submit business details for vetting
@login_required
def submit_business(request):

    if request.method == "POST":

        BusinessListing.objects.create(
            vendor=request.user,
            business_name=request.POST.get("business_name"),
            address=request.POST.get("address"),
            campus=request.POST.get("campus"),
            business_type=request.POST.get("business_type"),
            price_range=request.POST.get("price_range"),
            business_open=request.POST.get("business_open"),
            business_close=request.POST.get("business_close"),
            image=request.FILES.get("image"),
        )

        messages.success(request, "Business submitted successfully.")
        return redirect("dashboard:home")

    return redirect("dashboard:home")

#Function to edit business listing
@login_required
def edit_business(request, pk):
    # ✅ Ensure only owner can access this listing
    listing = get_object_or_404(
        BusinessListing,
        pk=pk,
        vendor=request.user
    )

    # 🚫 Block if NOT approved (your rule)
    if listing.status != "approved":
        messages.error(request, "Only approved listings can be edited.")
        return redirect("dashboard:home")

    if request.method == "POST":
        # ✅ ONLY allowed fields
        price_range = request.POST.get("price_range", "").strip()
        business_open = request.POST.get("business_open")
        business_close = request.POST.get("business_close")

        if not price_range or not business_open or not business_close:
            messages.error(request, "All fields are required.")
            return redirect("dashboard:edit", pk=listing.id)

        listing.price_range = price_range
        listing.business_open = business_open
        listing.business_close = business_close

        listing.save()

        messages.success(request, "Listing updated successfully.")
        return redirect("dashboard:home")

    return render(request, "dashboard/edit.html", {
        "listing": listing
    })