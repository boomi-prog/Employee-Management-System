
document.addEventListener("DOMContentLoaded", function () {

    const form = document.getElementById("employeeForm");

    if (!form) {
        console.log("Employee form not found");
        return;
    }

    // Validation patterns
    const patterns = {
        name: /^[A-Za-z]+(?:[A-Za-z .'-]*[A-Za-z])?$/,
        phone: /^[6-9][0-9]{9}$/,
        employeeId: /^EMP[0-9]{3,}$/,
        username: /^[A-Za-z0-9_]{5,}$/
    };

    // Show error message below input
    function showError(input, message) {

        input.classList.add("is-invalid");

        let error = input.parentElement.querySelector(".js-error");

        if (!error) {
            error = document.createElement("div");
            error.className = "invalid-feedback js-error d-block";
            input.insertAdjacentElement("afterend", error);
        }

        error.textContent = message;
    }

    // Remove error message
    function clearError(input) {

        input.classList.remove("is-invalid");

        const error = input.parentElement.querySelector(".js-error");

        if (error) {
            error.remove();
        }
    }

    // Validate individual field
    function validateField(input) {

        if (!input) return true;

        const value = input.value.trim();
        let message = "";

        switch (input.name) {

            case "name":
                if (!value) {
                    message = "Name is required.";
                } else if (!patterns.name.test(value)) {
                    message = "Enter a valid employee name.";
                }
                break;

            case "email":
                if (!value) {
                    message = "Email is required.";
                } else if (input.validity.typeMismatch) {
                    message = "Enter a valid email address.";
                }
                break;

            case "phone":
                if (!value) {
                    message = "Phone number is required.";
                } else if (!patterns.phone.test(value)) {
                    message = "Enter a valid 10 digit mobile number.";
                }
                break;

            case "employeeId":
                if (!value) {
                    message = "Employee ID is required.";
                } else if (!patterns.employeeId.test(value)) {
                    message = "Example: EMP001.";
                }
                break;

            case "username":
                if (!value) {
                    message = "Username is required.";
                } else if (!patterns.username.test(value)) {
                    message = "Username must contain at least 5 letters, numbers or underscores.";
                }
                break;

            case "password":
                if (!value) {
                    message = "Password is required.";
                } else if (value.length < 8) {
                    message = "Password must contain at least 8 characters.";
                } else if (!/[A-Za-z]/.test(value) || !/[0-9]/.test(value)) {
                    message = "Password must contain a letter and a number.";
                }
                break;

            case "dob":
                if (!value) {
                    message = "Date of birth is required.";
                }
                break;

            case "joiningDate":
                if (!value) {
                    message = "Joining date is required.";
                }
                break;
        }

        if (message) {
            showError(input, message);
            return false;
        }

        clearError(input);
        return true;
    }

    // Fields to validate
    const fields = [
        "id_name",
        "id_email",
        "id_phone",
        "id_employeeId",
        "id_dob",
        "id_joiningDate",
        "id_username",
        "id_password"
    ];

    const inputs = fields
        .map(id => document.getElementById(id))
        .filter(input => input !== null);

    // Validate when user leaves input
    inputs.forEach(input => {

        input.addEventListener("blur", function () {
            validateField(input);
        });

        // Remove error when user corrects input
        input.addEventListener("input", function () {
            validateField(input);
        });

        input.addEventListener("change", function () {
            validateField(input);
        });
    });

    // Validate on form submit
    form.addEventListener("submit", function (event) {

        let isValid = true;

        inputs.forEach(input => {
            if (!validateField(input)) {
                isValid = false;
            }
        });

        // Check joining date after DOB
        const dob = document.getElementById("id_dob");
        const joiningDate = document.getElementById("id_joiningDate");

        if (dob && joiningDate && dob.value && joiningDate.value) {

            if (joiningDate.value <= dob.value) {
                showError(
                    joiningDate,
                    "Joining date must be after date of birth."
                );
                isValid = false;
            }
        }

        if (!isValid) {
            event.preventDefault();
        }
    });

});
