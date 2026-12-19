document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll(".keypad").forEach((pad) => {
    const target = document.getElementById(pad.dataset.target);
    if (!target) return;
    pad.addEventListener("click", (event) => {
      const key = event.target.closest("button");
      if (!key) return;
      if (key.dataset.key !== undefined && target.value.length < 4) target.value += key.dataset.key;
      if (key.dataset.action === "clear") target.value = "";
      if (key.dataset.action === "back") target.value = target.value.slice(0, -1);
      target.focus();
    });
  });
});
