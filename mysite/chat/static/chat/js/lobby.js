const roomInput = document.getElementById("room");
const createBtn = document.getElementById("create");
const findBtn = document.getElementById("find");


function getCookie(name){
    return document.cookie.split("; ")
        .find(row => row.startsWith(name+"="))
        ?.split("=")[1];
}

const csrftoken = getCookie("csrftoken");

function goToRoom(room){
    location.href = "/chat/" + encodeURIComponent(room) + "/";
}

createBtn.onclick = async () => {
    const room = roomInput.value.trim();
    if(!room) return;

    const res = await fetch(API,{
        method:"POST",
        headers:{
            "Content-Type":"application/json",
            "X-CSRFToken":csrftoken
        },
        body:JSON.stringify({name:room})
    });

    if(res.ok) goToRoom(room);
};

findBtn.onclick = async () => {
    const room = roomInput.value.trim();
    if(!room) return;

    const res = await fetch(`${API}?name=${encodeURIComponent(room)}`);
    const data = await res.json();

    if(data.length) goToRoom(room);
    else alert("Room not found");
};

roomInput.addEventListener("keypress", e=>{
    if(e.key==="Enter") findBtn.click();
});

roomInput.focus();