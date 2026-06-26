const chatBox = document.getElementById("chat-box");
const input = document.getElementById("user-input");
const sendBtn = document.getElementById("send-btn");
const themeBtn = document.getElementById("theme-btn");

// =============================
// Current Time
// =============================

function getTime() {

    const now = new Date();

    return now.toLocaleTimeString([], {
        hour: "2-digit",
        minute: "2-digit"
    });

}

// =============================
// Add Message
// =============================

function addMessage(message, sender) {

    const wrapper = document.createElement("div");

    wrapper.className = `message ${sender}`;

    const avatar = document.createElement("div");

    avatar.className = "avatar";

    avatar.innerHTML = sender === "user" ? "👤" : "🤖";

    const bubble = document.createElement("div");

    bubble.className = "bubble";

    bubble.innerHTML = `
        <p>${message}</p>
        <span class="time">${getTime()}</span>
    `;

    if (sender === "user") {

        wrapper.appendChild(bubble);
        wrapper.appendChild(avatar);

    } else {

        wrapper.appendChild(avatar);
        wrapper.appendChild(bubble);

    }

    chatBox.appendChild(wrapper);

    chatBox.scrollTop = chatBox.scrollHeight;

}

// =============================
// Typing Animation
// =============================

function showTyping() {

    const typing = document.createElement("div");

    typing.className = "message bot";

    typing.id = "typing";

    typing.innerHTML = `
        <div class="avatar">🤖</div>

        <div class="bubble">
            Typing...
        </div>
    `;

    chatBox.appendChild(typing);

    chatBox.scrollTop = chatBox.scrollHeight;

}

function removeTyping() {

    const typing = document.getElementById("typing");

    if (typing)
        typing.remove();

}

// =============================
// Send Message
// =============================

async function sendMessage() {

    const message = input.value.trim();

    if (message === "")
        return;

    addMessage(message, "user");

    input.value = "";

    showTyping();

    try {

        const response = await fetch("/chat", {

            method: "POST",

            headers: {

                "Content-Type": "application/json"

            },

            body: JSON.stringify({

                message: message

            })

        });

        const data = await response.json();

        removeTyping();

        addMessage(data.reply, "bot");

    }

    catch (error) {

        removeTyping();

        addMessage("❌ Server Error!", "bot");

    }

}

// =============================
// Events
// =============================

sendBtn.addEventListener("click", sendMessage);

input.addEventListener("keypress", function (e) {

    if (e.key === "Enter") {

        sendMessage();

    }

});

// =============================
// Dark Mode
// =============================

let dark = false;

themeBtn.addEventListener("click", () => {

    dark = !dark;

    document.body.classList.toggle("dark");

    themeBtn.innerHTML = dark
        ? '<i class="fa-solid fa-sun"></i>'
        : '<i class="fa-solid fa-moon"></i>';

});
const clearBtn = document.getElementById("clear-btn");

clearBtn.addEventListener("click", () => {

    chatBox.innerHTML = `

        <div class="message bot">

            <div class="avatar">🤖</div>

            <div class="bubble">

                Hello! 👋 <br>
                Ask me anything.

            </div>

        </div>

    `;

});
const downloadBtn = document.getElementById("download-btn");

downloadBtn.addEventListener("click",()=>{

    const text=chatBox.innerText;

    const blob=new Blob([text],{type:"text/plain"});

    const link=document.createElement("a");

    link.href=URL.createObjectURL(blob);

    link.download="chat_history.txt";

    link.click();

});