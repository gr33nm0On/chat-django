const username = JSON.parse(document.getElementById("username").textContent);
const user_id= JSON.parse(document.getElementById("user_id").textContent);
const room_name = JSON.parse(document.getElementById("room_name").textContent);
const room_id = JSON.parse(document.getElementById("room_id").textContent);
const MESSAGE_LIST_API = MESSAGE_API + "?group=" + room_id;

const messagesDOM = document.getElementById("messagesDOM");
const input = document.getElementById("message-input");
const btn = document.getElementById("message-submit");

document.getElementById("room-name-display").textContent = room_name;

input.focus();

function addNewMessage(user, content) {
    const div = document.createElement("div");
    div.className = "message " + (user === username ? "own" : "other");
    div.textContent = `${user}: ${content}`;

    messagesDOM.appendChild(div);
    messagesDOM.scrollTop = messagesDOM.scrollHeight;
}

function addMessage(user, content) {
    const div = document.createElement("div");
    div.className = "message " + (user === username ? "own" : "other");
    div.textContent = `${user}: ${content}`;

    messagesDOM.insertBefore(div, messagesDOM.firstChild);
    messagesDOM.scrollTop = messagesDOM.scrollHeight;
}

function renderMessages(messages){
    messages.forEach(m => addMessage(m.user.username, m.content));
}

// LOAD HISTORY
async function fetchAllMessages() {
    let page = 1;
    let hasNext = true;

    while (hasNext) {
        try {
            const response = await fetch(MESSAGE_LIST_API + "&page=" + page);
            const json = await response.json();
            renderMessages(json.results);

            if (json.hasNext) {
                page += 1;
            } else {
                hasNext = false;
            }
        } catch (error) {
            console.error(error);
            break;
        }
    }
}
fetchAllMessages();

// WEBSOCKET
const ws_scheme = location.protocol === "https:" ? "wss" : "ws";
const ws = new WebSocket(`${ws_scheme}://${location.host}/ws/chat/${encodeURIComponent(room_name)}/?username=${encodeURIComponent(username)}`);

ws.onmessage = e=>{
    const data = JSON.parse(e.data);
    addNewMessage(data.user, data.content);
};

// CSRF
const csrftoken = getCookie("csrftoken");

// SEND MESSAGE
function sendMessage(){
    const message = input.value.trim();
    if(!message) return;

    const data = {user_id:user_id, user_username:username, content:message, group:room_id};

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
