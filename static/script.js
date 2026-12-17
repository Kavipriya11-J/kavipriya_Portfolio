const modal = document.getElementById("contactModal");
const form = document.getElementById("contactForm");
const statusText = document.getElementById("formStatus");

function openModal() {
  modal.classList.add("active");
}

function closeModal() {
  modal.classList.remove("active");
  statusText.textContent = "";
}

modal.addEventListener("click", (e) => {
  if (e.target === modal) closeModal();
});

form.addEventListener("submit", async (e) => {
  e.preventDefault();
  statusText.textContent = "Sending...";

  const payload = {
    name: document.getElementById("name").value.trim(),
    email: document.getElementById("email").value.trim(),
    message: document.getElementById("message").value.trim(),
  };

  try {
    const res = await fetch("/api/contact", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    const data = await res.json();
    statusText.textContent = data.message || "Message sent!";
    form.reset();
  } catch (err) {
    statusText.textContent = "Could not send message. Make sure FastAPI is running.";
  }
});