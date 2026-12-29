document.addEventListener("DOMContentLoaded", function () {
    const btn = document.querySelector(".login-btn");

    btn.addEventListener("click", async function () {
        const email = document.getElementById("email").value;
        const password = document.getElementById("password").value;
        const formData = new FormData();

        formData.append("email", email);
        formData.append("password", password);

        const response = await fetch("/login", {
            method: "POST",
            body: formData
        });

        const result = await response.json();

        if (result.success) {
            window.location.href = "/dashboard";
        } else {
            alert("Invalid email or password");
        }
    });
});
