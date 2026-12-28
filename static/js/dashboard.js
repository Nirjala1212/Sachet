const layout = document.getElementById("dashboardLayout");

const sidebar = document.getElementById("dashboardSidebar");

const toggleButton = document.getElementById("sidebarToggle");

const overlay = document.getElementById("sidebarOverlay");

const mobileScreen = window.matchMedia("(max-width: 800px)");

let desktopCollapsed = false;


// Update navigation accessibility

function updateSidebar() {

    const isMobile = mobileScreen.matches;

    const isOpen = isMobile
        ? layout.classList.contains("sidebar-open")
        : !desktopCollapsed;

    toggleButton.setAttribute(
        "aria-expanded",
        String(isOpen)
    );

    overlay.hidden = !(isMobile && isOpen);

    sidebar.inert = !isOpen;

}


// Close mobile sidebar

function closeMobileSidebar() {

    layout.classList.remove("sidebar-open");

    updateSidebar();

    toggleButton.focus();

}


// Toggle navigation

toggleButton.addEventListener("click", function () {

    if (mobileScreen.matches) {

        layout.classList.toggle("sidebar-open");

    } else {

        desktopCollapsed = !desktopCollapsed;

        layout.classList.toggle(
            "sidebar-collapsed",
            desktopCollapsed
        );

    }

    updateSidebar();

    if (
        mobileScreen.matches &&
        layout.classList.contains("sidebar-open")
    ) {

        sidebar.querySelector("a")?.focus();

    }

});


// Close when clicking the overlay

overlay.addEventListener("click", closeMobileSidebar);


// Close mobile sidebar after selecting a link

sidebar.querySelectorAll("a").forEach(function (link) {

    link.addEventListener("click", function () {

        if (mobileScreen.matches) {

            closeMobileSidebar();

        }

    });

});


// Close using Escape key

document.addEventListener("keydown", function (event) {

    if (
        event.key === "Escape" &&
        layout.classList.contains("sidebar-open")
    ) {

        closeMobileSidebar();

    }

});


// Reset navigation when screen size changes

mobileScreen.addEventListener("change", function () {

    layout.classList.remove("sidebar-open");

    layout.classList.toggle(
        "sidebar-collapsed",
        !mobileScreen.matches && desktopCollapsed
    );

    updateSidebar();

});


// Open profile panel when requested

function openProfilePanel() {

    if (window.location.hash === "#profile") {

        const profile = document.getElementById("profile");

        if (profile) {

            profile.open = true;

            profile.scrollIntoView();

        }

    }

}

window.addEventListener("hashchange", openProfilePanel);

openProfilePanel();

updateSidebar();