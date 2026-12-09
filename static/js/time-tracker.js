
let attendanceInterval;

function startAttendanceTimer() {

    const timer = document.getElementById("timer");

    clearInterval(attendanceInterval);

    const date = timer.dataset.date;
    const checkIn = timer.dataset.checkIn;
    const checkOut = timer.dataset.checkOut;

    if (!date || !checkIn || checkIn === "NaN") {
        timer.textContent = "00:00:00";
        return;
    }

    const clockInTime = new Date(`${date}T${checkIn}`).getTime();

    if (isNaN(clockInTime)) {
        timer.textContent = "00:00:00";
        return;
    }

    function updateTimer(endTime = Date.now()) {

        let seconds = Math.floor(
            (endTime - clockInTime) / 1000
        );

        seconds = Math.max(0, seconds);

        const hours = Math.floor(seconds / 3600);
        const minutes = Math.floor((seconds % 3600) / 60);
        const remainingSeconds = seconds % 60;

        timer.textContent =
            String(hours).padStart(2, "0") + ":" +
            String(minutes).padStart(2, "0") + ":" +
            String(remainingSeconds).padStart(2, "0");
    }

    if (checkOut && checkOut !== "NaN") {

        const clockOutTime =
            new Date(`${date}T${checkOut}`).getTime();

        if (!isNaN(clockOutTime)) {
            updateTimer(clockOutTime);
            return;
        }
    }

    updateTimer();

    attendanceInterval = setInterval(updateTimer, 1000);
}


startAttendanceTimer();
