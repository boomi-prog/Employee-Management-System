
let attendanceInterval;

function formatDisplayTime(time) {

    if (!time || typeof time !== "string" || !time.includes(":")) {
        return "0:00";
    }

    const [hours, minutes] = time.split(":");

    const hour = Number(hours);

    if (!Number.isFinite(hour) || !minutes) {
        return "0:00";
    }

    const period = hour >= 12 ? "PM" : "AM";
    const displayHour = hour % 12 || 12;

    return `${displayHour}:${minutes} ${period}`;
}


function startAttendanceTimer() {

    const timer = document.getElementById("timer");

    if (!timer) return;

    clearInterval(attendanceInterval);
    attendanceInterval = null;

    const date = timer.dataset.date;
    const checkIn = timer.dataset.checkIn;
    const checkOut = timer.dataset.checkOut;

  
    if (
        !date ||
        !checkIn ||
        ["NaN", "undefined", "null", "None"].includes(checkIn)
    ) {
        timer.textContent = "00:00:00";
        return;
    }


    const clockInTime = new Date(
        `${date}T${checkIn}`
    ).getTime();


    if (!Number.isFinite(clockInTime)) {
        timer.textContent = "00:00:00";
        return;
    }

    function updateTimer(endTime = Date.now()) {

        let seconds = Math.floor(
            (endTime - clockInTime) / 1000
        );

        if (!Number.isFinite(seconds)) {
            timer.textContent = "00:00:00";
            clearInterval(attendanceInterval);
            attendanceInterval = null;
            return;
        }

        seconds = Math.max(0, seconds);

        const hours = Math.floor(seconds / 3600);

        const minutes = Math.floor(
            (seconds % 3600) / 60
        );

        const remainingSeconds = seconds % 60;

        timer.textContent =
            String(hours).padStart(2, "0") + ":" +
            String(minutes).padStart(2, "0") + ":" +
            String(remainingSeconds).padStart(2, "0");
    }


    if (
        checkOut &&
        !["NaN", "undefined", "null", "None"].includes(checkOut)
    ) {

        const clockOutTime = new Date(
            `${date}T${checkOut}`
        ).getTime();

        if (
            Number.isFinite(clockOutTime) &&
            clockOutTime >= clockInTime
        ) {
            updateTimer(clockOutTime);
            return;
        }
    }


    updateTimer();

    attendanceInterval = setInterval(updateTimer, 1000);
}


async function attendanceAction(action) {

    const csrfToken = document.querySelector(
        '#attendanceForm [name=csrfmiddlewaretoken]'
    )?.value;

    const formData = new FormData();

    formData.append('action', action);

    const message = document.getElementById("attendanceMessage");

    const timer = document.getElementById("timer");

    const buttons = document.getElementById("attendanceButtons");

    if (!csrfToken || !timer || !buttons) {
        if (message) {
            message.innerText = "Required elements not found!";
        }
        return;
    }


    const clickedButton = buttons.querySelector("button");

    if (clickedButton) {
        clickedButton.disabled = true;
    }

    try {

        const response = await fetch(window.location.href, {

            method: 'POST',

            headers: {
                'X-CSRFToken': csrfToken
            },

            body: formData
        });

        if (!response.ok) {
            throw new Error("Server error: " + response.status);
        }

        const data = await response.json();

        message.innerText = data.message || "";

        if (!data.success) {

            if (clickedButton) {
                clickedButton.disabled = false;
            }

            return;
        }

        timer.dataset.date = data.date || "";


        if (action === "check_in") {

            timer.dataset.checkIn = data.check_in_time || "";

            timer.dataset.checkOut = data.check_out_time || "";

            document.getElementById("checkInTime").innerText =
                formatDisplayTime(data.check_in_time);

            document.getElementById("attendanceStatus").innerHTML =
                '<span class="running-badge"><span></span> On Duty</span>';

            buttons.innerHTML = `
                <button type="button"
                    class="clock-box-1 border-0 p-3 attendance-btn"
                    onclick="attendanceAction('check_out')">

                    <h5 class="text-white mb-0">Check Out</h5>

                </button>
            `;

        }

        else if (action === "check_out") {

            timer.dataset.checkOut = data.check_out_time || "";

            document.getElementById("checkOutTime").innerText =
                formatDisplayTime(data.check_out_time);

            document.getElementById("attendanceStatus").innerHTML =
                '<span class="running-badge">Completed</span>';

            buttons.innerHTML = `
                <button type="button"
                    class="clock-box-1 border-0 p-3"
                    disabled>

                    <h5 class="text-white mb-0">Completed</h5>

                </button>
            `;
        }
        startAttendanceTimer();

    }

    catch (error) {

        console.error("Attendance Error:", error);

        message.innerText = "Something went wrong!";

        if (clickedButton && clickedButton.isConnected) {
            clickedButton.disabled = false;
        }
    }
}

document.addEventListener("DOMContentLoaded", function () {

    startAttendanceTimer();

});
