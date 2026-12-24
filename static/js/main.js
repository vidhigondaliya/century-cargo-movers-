document.addEventListener("DOMContentLoaded", function () {
    const toggleBtn = document.querySelector("[data-nav-toggle]");
    const navMenu = document.querySelector("[data-nav-menu]");

    if (!toggleBtn || !navMenu) {
        return;
    }

    toggleBtn.addEventListener("click", function () {
        const isOpen = navMenu.classList.toggle("is-open");
        toggleBtn.setAttribute("aria-expanded", String(isOpen));
    });
});
