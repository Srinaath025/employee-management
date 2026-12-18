
function validateForm() {

    const name = document.getElementById("full_name").value.trim();
    const mobile = document.getElementById("mobile").value.trim();

    const namePattern = /^[A-Za-z ]+$/;
    const mobilePattern = /^[0-9]{10}$/;

    if (!namePattern.test(name)) {
        alert("Name must contain only alphabets and spaces.");
        return false;
    }

    if (!mobilePattern.test(mobile)) {
        alert("Mobile number must contain exactly 10 digits.");
        return false;
    }

    return true;
}
