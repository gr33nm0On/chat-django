const roomInput = document.getElementById("room");
const createBtn = document.getElementById("create");
const findBtn = document.getElementById("find");

const csrftoken = getCookie("csrftoken");

function addUser(roomId) {
    fetch("/api/group/" + encodeURIComponent(roomId) + "/add_user/");
}

function goToRoom(room) {
    location.href = "/chat/" + encodeURIComponent(room) + "/";
}

createBtn.onclick = async () => {
    const room = roomInput.value.trim();
    if (!room) return;

    const res = await fetch(API, {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
            "X-CSRFToken": csrftoken
        },
        body: JSON.stringify({ name: room })
    });

    console.log(res);
    if (res.ok) {
        const data = await res.json();
        goToRoom(room);
    } else alert("Room already exists");
};

findBtn.onclick = async () => {
    const room = roomInput.value.trim();
    if (!room) return;

    const res = await fetch(`${API}?name=${encodeURIComponent(room)}`);
    const data = await res.json();

    if (data.length) {
        addUser(data.id);
        goToRoom(room);
    } else alert("Room not found");
};

function loadGroups() {
    const groupsList = document.getElementById("groups-list");
    fetch(USER_GROUPS_API)
        .then(response => response.json())
        .then(json => {
            const groups = json.groups;
            console.log('Группы:', groups);

            if (Array.isArray(groups)) {
                groupsList.innerHTML = '';
                groups.forEach(group => {
                    groupsList.innerHTML += `<li><a href='/chat/${group.name}'>${group.name}</a></li>`;
                });
            }
        });
}
function loadInvites() {
    const invitesList = document.getElementById("invites-list");
    fetch(USER_INVITES_API)
        .then(response => response.json())
        .then(json => {
            const invites = json.chat_invites;
            console.log('Invites:', invites);

            if (Array.isArray(invites)) {
                invitesList.innerHTML = '';
                invites.forEach(invite => {
                    const btn = document.createElement("button");
                    btn.className = "invite-btn";
                    btn.dataset.id = invite.id;
                    btn.dataset.name = invite.name;
                    btn.textContent = invite.name;
                    invitesList.appendChild(btn);
                });
            }
        });

    invitesList.addEventListener("click", async (e) => {
        if (e.target.classList.contains("invite-btn")) {
            const id = e.target.dataset.id;
            const name = e.target.dataset.name;
            await fetch(`/api/group/${id}/add_user/`);
            document.location.href = `/chat/${name}/`;
        }
    });
}

document.addEventListener("DOMContentLoaded", function () {
    loadGroups();
    loadInvites();
    roomInput.focus();
    roomInput.addEventListener("keypress", e => {
        if (e.key === "Enter") findBtn.click();
    });
});