document.addEventListener("DOMContentLoaded", () => {
  const contactSection = document.querySelector("form[action*='contact']");
  if (contactSection) {
    contactSection.addEventListener("submit", () => {
      contactSection.classList.add("was-submitted");
    });
  }
});

