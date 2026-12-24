document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll(".status-select").forEach((select) => {
    select.addEventListener("change", async () => {
      const issueId = select.dataset.issueId;
      const newStatus = select.value;
      const previousValue = select.dataset.prevValue || newStatus;
      select.disabled = true;

      try {
        const res = await fetch(`/issues/${issueId}`, {
          method: "PATCH",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ status: newStatus }),
        });
        if (!res.ok) {
          const err = await res.json().catch(() => ({}));
          throw new Error(err.detail || `Request failed (${res.status})`);
        }
        select.dataset.prevValue = newStatus;
        window.location.href = `/?msg=${encodeURIComponent(`Status updated to ${newStatus}`)}&msg_type=success`;
      } catch (e) {
        select.value = previousValue;
        alert(`Failed to update status: ${e.message}`);
      } finally {
        select.disabled = false;
      }
    });
    select.dataset.prevValue = select.value;
  });
});
