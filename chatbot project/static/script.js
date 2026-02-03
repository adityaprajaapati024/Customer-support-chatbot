function showHome(){
    switchPage("home","Home");
}

function showChat(){
    switchPage("chat-page","Chat");
}

function switchPage(id,title){
    document.querySelectorAll(".page").forEach(p=>p.classList.remove("active"));
    document.getElementById(id).classList.add("active");
    document.getElementById("page-title").innerText = title;
}

function send(){
    let msg = document.getElementById("msg").value;
    if(msg.trim()==="") return;

    document.getElementById("chat").innerHTML +=
        `<div class="user-msg">${msg}</div>`;

    fetch("/chat",{
        method:"POST",
        headers:{"Content-Type":"application/json"},
        body:JSON.stringify({message:msg})
    })
    .then(res=>res.json())
    .then(data=>{
        document.getElementById("chat").innerHTML +=
            `<div class="bot-msg">${data.reply}</div>`;

        if(data.suggestions.length>0){
            document.getElementById("suggestions").innerHTML =
                data.suggestions.map(
                    s=>`<div onclick="sendQuick('${s}')">${s}</div>`
                ).join("");
        }
    });

    document.getElementById("msg").value="";
}

function sendQuick(q){
    showChat();
    document.getElementById("msg").value=q;
    send();
}

function loadHistory(){
    fetch("/history")
    .then(res=>res.json())
    .then(data=>{
        document.getElementById("history").innerHTML =
            data.map(h=>`<div>• ${h.message}</div>`).join("");
    });
}
