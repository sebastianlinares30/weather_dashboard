document.addEventListener("DOMContentLoaded", function () {
    const signUpForm = document.getElementById("sign-up-form");

    signUpForm.addEventListener("submit", async function (event) {
        event.preventDefault();

        const formData = new FormData(signUpForm);
        const response = await fetch("/sign-up", {
            method: "POST",
            body: formData
        });

        const result = await response.json();

        if (result.success) {
            alert("Account created successfully!");
            window.location.href = "/login";
        } else {
            alert("Unable to create account");
        }
    });
});
