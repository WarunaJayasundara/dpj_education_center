document.addEventListener("DOMContentLoaded", function () {
  const toggler = document.querySelector(".navbar-toggler");
  const menu = document.querySelector("#navMenu");
  if (toggler && menu) toggler.addEventListener("click", () => menu.classList.toggle("show"));
});
