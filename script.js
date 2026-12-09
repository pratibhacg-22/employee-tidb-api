const API = "https://employee-tidb-api.onrender.com/";

async function loadEmployees() {

    try {

        let response = await fetch(`${API}/employees`);

        let data = await response.json();

        let rows = "";

        data.forEach(emp => {

            rows += `
            <tr>
                <td>${emp[0]}</td>
                <td>${emp[1]}</td>
                <td>${emp[2]}</td>
                <td>${emp[3]}</td>
                <td>
                    <button onclick="deleteEmployee(${emp[0]})">
                        Delete
                    </button>
                </td>
            </tr>
            `;

        });

        document.getElementById("employeeTable").innerHTML = rows;

    }
    catch(error) {

        console.error(error);

        alert("Error loading employees");
    }
}

async function addEmployee() {

    try {

        const employee = {

            emp_id: parseInt(
                document.getElementById("emp_id").value
            ),

            emp_name:
                document.getElementById("emp_name").value,

            department:
                document.getElementById("department").value,

            salary: parseFloat(
                document.getElementById("salary").value
            )
        };

        await fetch(`${API}/employee`, {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(employee)

        });

        alert("Employee Added Successfully");

        document.getElementById("emp_id").value = "";
        document.getElementById("emp_name").value = "";
        document.getElementById("department").value = "";
        document.getElementById("salary").value = "";

        loadEmployees();

    }
    catch(error) {

        console.error(error);

        alert("Error adding employee");
    }
}

async function deleteEmployee(id) {

    try {

        await fetch(`${API}/employee/${id}`, {

            method: "DELETE"

        });

        alert("Employee Deleted");

        loadEmployees();

    }
    catch(error) {

        console.error(error);

        alert("Error deleting employee");
    }
}

// Auto load when page opens
loadEmployees();