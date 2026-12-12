async function executeLogin() {
    const formData = new FormData();
    formData.append("username", document.getElementById("username").value);
    formData.append("password", document.getElementById("password").value);

    const res = await fetch("/api/login", { method: "POST", body: formData });
    const data = await res.json();

    if (res.ok) {
        document.getElementById("login-section").classList.add("hidden");
        document.getElementById("dashboard-section").classList.remove("hidden");
        loadFiles();
    } else {
        document.getElementById("msg").innerText = ">> " + data.detail;
    }
}

async function uploadFile() {
    const fileInput = document.getElementById("fileInput");
    if (!fileInput.files.length) return;
    const formData = new FormData();
    formData.append("file", fileInput.files[0]);

    document.getElementById("upload-status").innerText = ">> UPLOADING...";
    const res = await fetch("/api/upload", { method: "POST", body: formData });
    if (res.ok) {
        document.getElementById("upload-status").innerText = ">> UPLOAD_COMPLETE";
        fileInput.value = "";
        loadFiles();
    }
}

async function loadFiles() {
    const res = await fetch("/api/files");
    const data = await res.json();
    const container = document.getElementById("files-container");
    container.innerHTML = data.files.length ? "" : "<div style='font-size:12px;color:#64748b;'>NO_FILES_FOUND</div>";
    data.files.forEach(file => {
        container.innerHTML += `
            <div class="file-item">
                <span>${file}</span>
                <a href="/api/download/${file}" download>[ GET ]</a>
            </div>`;
    });
}
