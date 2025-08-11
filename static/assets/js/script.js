function showAlert() {
    const alertBox = document.getElementById("successAlert");
    alertBox.style.display = "block";

    // Optional: Hide alert after 4 seconds
    setTimeout(() => {
        alertBox.style.display = "none";
    }, 4000);
}