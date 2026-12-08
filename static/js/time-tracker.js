let attendanceInterval;

function startAttendanceTimer() {

    const timer = document.getElementById("timer");

    clearInterval(attendanceInterval);

    const date = timer.dataset.date;
    const checkIn = timer.dataset.checkIn;
    const checkOut = timer.dataset.checkOut;

    if (!date || !checkIn) {
        timer.textContent = "00:00:00";
        return;
    }

    const clockInTime = new Date(`${date}T${checkIn}`).getTime();

    if (checkOut) {

        const clockOutTime = new Date(`${date}T${checkOut}`).getTime();

        updateTimer(clockOutTime);
        return;
    }

    // Check Out pannala na current time varaikkum run aaganum
    function updateTimer(endTime = Date.now()) {

        let seconds = Math.floor((endTime - clockInTime) / 1000);

        seconds = Math.max(0, seconds);

        const hours = Math.floor(seconds / 3600);
        const minutes = Math.floor((seconds % 3600) / 60);
        const remainingSeconds = seconds % 60;

        timer.textContent =
            String(hours).padStart(2, "0") + ":" +
            String(minutes).padStart(2, "0") + ":" +
            String(remainingSeconds).padStart(2, "0");
    }

    updateTimer();

    attendanceInterval = setInterval(updateTimer, 1000);
}