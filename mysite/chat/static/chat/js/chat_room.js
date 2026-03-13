const username = JSON.parse(document.getElementById("username").textContent);
const room_name = JSON.parse(document.getElementById("room_name").textContent);
const room_id = JSON.parse(document.getElementById("room_id").textContent);
const MESSAGE_LIST_API = MESSAGE_API + "?group=" + room_id;

const messagesDOM = document.getElementById("messagesDOM");
const input = document.getElementById("message-input");
const btn = document.getElementById("message-submit");

document.getElementById("room-name-display").textContent = room_name;

input.focus();

function addMessage(user, content){
    const div = document.createElement("div");
    div.className = "message " + (user === username ? "own" : "other");
    div.textContent = `${user}: ${content}`;
    messagesDOM.appendChild(div);
    messagesDOM.scrollTop = messagesDOM.scrollHeight;
}

function renderMessages(messages){
    messages.forEach(m => addMessage(m.user, m.content));
}

// LOAD HISTORY
fetch(MESSAGE_LIST_API)
.then(r=>r.json())
.then(renderMessages)
.catch(console.error);

// WEBSOCKET
const ws_scheme = location.protocol === "https:" ? "wss" : "ws";
const ws = new WebSocket(`${ws_scheme}://${location.host}/ws/chat/${encodeURIComponent(room_name)}/?username=${encodeURIComponent(username)}`);

ws.onmessage = e=>{
    const data = JSON.parse(e.data);
    addMessage(data.user, data.content);
};

// CSRF
function getCookie(name){
    return document.cookie.split("; ")
        .find(c=>c.startsWith(name+"="))
        ?.split("=")[1];
}

const csrftoken = getCookie("csrftoken");

// SEND MESSAGE
function sendMessage(){
    const message = input.value.trim();
    if(!message) return;

    const data = {user:username, content:message, group:room_id};

    fetch(MESSAGE_API,{
        method:"POST",
        headers:{
            "Content-Type":"application/json",
            "X-CSRFToken":csrftoken
        },
        body:JSON.stringify(data)
    })
    .then(r=>r.json())
    .then(res=>console.log("saved:",res))
    .catch(console.error);

    ws.send(JSON.stringify(data));

    input.value="";
}

btn.onclick = sendMessage;

input.addEventListener("keydown",e=>{
    if(e.key==="Enter" && !e.shiftKey){
        e.preventDefault();
        sendMessage();
    }
});
