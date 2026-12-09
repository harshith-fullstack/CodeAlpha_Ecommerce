document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll(".message").forEach((message) => {
    window.setTimeout(() => {
      message.classList.add("message-hide");
      window.setTimeout(() => message.remove(), 450);
    }, 4200);
  });

  document.querySelectorAll('input[type="number"]').forEach((input) => {
    input.addEventListener("change", () => {
      const min = Number(input.min || 0);
      const max = Number(input.max || 999);
      let value = Number(input.value || min);
      input.value = Math.max(min, Math.min(max, value));
    });
  });

  const revealTargets = document.querySelectorAll(".product-card, .manifesto");
  if ("IntersectionObserver" in window) {
    const observer = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("revealed");
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.08 });
    revealTargets.forEach((target) => {
      target.classList.add("reveal-ready");
      observer.observe(target);
    });
  }
});
