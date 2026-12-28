const registerButtons =
    document.querySelectorAll(".register-toggle");

registerButtons.forEach(function (button) {

    button.addEventListener("click", function () {

        const passwordInput =
            document.getElementById(button.dataset.target);

        if (!passwordInput) {
            return;
        }

        const isHidden =
            passwordInput.type === "password";

        passwordInput.type =
            isHidden ? "text" : "password";

        button.textContent =
            isHidden ? "Hide" : "Show";

        button.setAttribute(
            "aria-pressed",
            String(isHidden)
        );

    });

});