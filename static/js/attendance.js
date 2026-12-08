
document.addEventListener("DOMContentLoaded", function () {

    const calendars = document.querySelectorAll(".calendar-card");

    calendars.forEach(calendar => {

        const monthYear = calendar.querySelector(".month-year");
        const prevMonth = calendar.querySelector(".prev-month");
        const nextMonth = calendar.querySelector(".next-month");
        const calendarGrid = calendar.querySelector(".calendar-grid");

        let currentDate = new Date();

        function generateCalendar() {

            const month = currentDate.getMonth();
            const year = currentDate.getFullYear();

            const firstDay = new Date(year, month, 1).getDay();
            const lastDate = new Date(year, month + 1, 0).getDate();

            monthYear.innerText = currentDate.toLocaleString("en-US", {
                month: "long",
                year: "numeric"
            });

            calendarGrid.innerHTML = "";

       
            for (let i = 0; i < firstDay; i++) {

                const empty = document.createElement("div");

                empty.classList.add("empty");

                calendarGrid.appendChild(empty);
            }

      
            for (let day = 1; day <= lastDate; day++) {

                const dateBox = document.createElement("div");

                dateBox.classList.add("date-box");

                dateBox.innerText = day;

                const today = new Date();

             
                if (
                    day === today.getDate() &&
                    month === today.getMonth() &&
                    year === today.getFullYear()
                ) {
                    dateBox.classList.add("today-date");
                }

                const date = new Date(year, month, day);

                const weekDay = date.getDay();

                if (weekDay === 0 || weekDay === 6) {
                    dateBox.classList.add("weekend-date");
                }

                calendarGrid.appendChild(dateBox);
            }
        }

        prevMonth.addEventListener("click", function () {

            currentDate.setDate(1);

            currentDate.setMonth(currentDate.getMonth() - 1);

            generateCalendar();

        });

        nextMonth.addEventListener("click", function () {

            currentDate.setDate(1);

            currentDate.setMonth(currentDate.getMonth() + 1);

            generateCalendar();

        });
        generateCalendar();
    });

});
