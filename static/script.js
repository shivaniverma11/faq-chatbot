const chatWindow = document.getElementById("chatWindow");
const userInput = document.getElementById("userInput");
const sendBtn = document.getElementById("sendBtn");
const suggestions = document.getElementById("suggestions");

function addMessage(text, sender, confidence) {
  const msgDiv = document.createElement("div");
  msgDiv.className = `message ${sender}`;

  const bubble = document.createElement("div");
  bubble.className = "bubble";
  bubble.textContent = text;
  msgDiv.appendChild(bubble);

  if (sender === "bot" && confidence !== undefined) {
    const conf = document.createElement("div");
    conf.className = "confidence";
    conf.textContent = `match confidence: ${(confidence * 100).toFixed(0)}%`;
    msgDiv.appendChild(conf);
  }

  chatWindow.appendChild(msgDiv);
  chatWindow.scrollTop = chatWindow.scrollHeight;
}

async function sendMessage(text) {
  const message = (text ?? userInput.value).trim();
  if (!message) return;

  addMessage(message, "user");
  userInput.value = "";
  sendBtn.disabled = true;

  try {
    const res = await fetch("/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message }),
    });
    const data = await res.json();

    if (!res.ok) {
      addMessage(data.error || "Something went wrong.", "bot");
    } else {
      addMessage(data.answer, "bot", data.confidence);
    }
  } catch (err) {
    addMessage("Network error. Is the server running?", "bot");
  } finally {
    sendBtn.disabled = false;
  }
}

sendBtn.addEventListener("click", () => sendMessage());

userInput.addEventListener("keydown", (e) => {
  if (e.key === "Enter") sendMessage();
});

suggestions.addEventListener("click", (e) => {
  if (e.target.classList.contains("chip")) {
    sendMessage(e.target.textContent);
  }
});
