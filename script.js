window.onload = loadTasks;

function loadTasks() {
    fetch("/tasks")
    .then(res => res.json())
    .then(data => {
        let table = document.getElementById("taskTable");
        table.innerHTML = "";

        data.forEach(t => {
            table.innerHTML += `
                <tr>
                    <td>${t.id}</td>
                    <td>${t.name}</td>
                    <td>${t.task}</td>
                    <td>
                        <button class="btn-done" onclick="markDone(${t.id})">Done</button>
                        <button class="btn-delete" onclick="deleteTask(${t.id})">Delete</button>
                    </td>
                    <td>${t.status}</td>
                </tr>
            `;
        });
    });
}

function addTask() {
    let name = document.getElementById("name").value;
    let task = document.getElementById("task").value;

    if (!name || !task) {
        alert("Fill all fields");
        return;
    }

    fetch("/add", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name, task })
    }).then(() => {
        loadTasks();
        document.getElementById("name").value = "";
        document.getElementById("task").value = "";
    });
}

function markDone(id) {
    fetch(`/done/${id}`, { method: "POST" })
        .then(() => loadTasks());
}

function deleteTask(id) {
    fetch(`/delete/${id}`, { method: "POST" })
        .then(() => loadTasks());
}
