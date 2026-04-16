
  const listingStatus = "approved"; 
  // change to: "pending" | "approved" | "rejected"

  const actionCell = document.getElementById("listingAction");
  const badge = document.getElementById("listingStatusBadge");

  const pendingCount = document.getElementById("pendingCount");
  const approvedCount = document.getElementById("approvedCount");

  let rejectionReason = "Your shop image is unclear. Please upload a clearer front view.";

  if (listingStatus === "approved") {

    badge.className = "status-pill status-approved";
    badge.textContent = "Approved";

    actionCell.innerHTML = `
      <a href="edit.html" class="btn btn-outline-primary btn-sm">
        <i class="fa-solid fa-pen-to-square me-1"></i>
        Edit Listing
      </a>
    `;

    pendingCount.textContent = 0;
    approvedCount.textContent = 1;

  } 
  else if (listingStatus === "pending") {

    badge.className = "status-pill status-pending";
    badge.textContent = "Pending Approval";

    actionCell.innerHTML = `
      <button class="btn btn-outline-secondary btn-sm" disabled>
        Awaiting Approval
      </button>
    `;

    pendingCount.textContent = 1;
    approvedCount.textContent = 0;
  } 
  else if (listingStatus === "rejected") {

    badge.className = "status-pill status-rejected";
    badge.textContent = "Rejected";

    actionCell.innerHTML = `
      <div class="alert alert-danger p-2 small mb-2">
        <strong>Rejected:</strong> ${rejectionReason}
      </div>

      <button class="btn btn-primary btn-sm">
        Resubmit Listing
      </button>
    `;

    pendingCount.textContent = 0;
    approvedCount.textContent = 0;
  }
