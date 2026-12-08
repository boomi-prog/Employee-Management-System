const ctx = document.getElementById("employeeChart");

new Chart(ctx, {
    type: "bar",
    data: {
        labels: ["Jan", "Feb", "March", "April", "May", "June","July","Aug","Sep","Oct","Nov","Dec"],
        datasets: [{
            label: "Employees",
            data: [5,2,3,4,5,7,8,5,6,7,4,7],
            backgroundColor: "#f45f49",
            borderRadius: 8,
            barThickness: 35
        }]
    },
    options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
            legend: {
                display: false
            }
        },
        scales: {
            y: {
                beginAtZero: true
            },
            x: {
                grid: {
                    display: false
                }
            }
        }
    }
});