
const chatMessages = document.getElementById("chat-messages");
const userInput = document.getElementById("user-input");
const sendButton = document.getElementById("send-button");

const API_URL = "http://127.0.0.1:8000/chat";

let conversationHistory = [];
let historyLoaded = false;

let conversationId = localStorage.getItem("shopsphere_conversation_id");

if (!conversationId) {
    conversationId = crypto.randomUUID();
    localStorage.setItem("shopsphere_conversation_id", conversationId);
}

// Load previous conversation from Databricks
async function loadConversation() {
    try {
        const response = await fetch(
            `http://127.0.0.1:8000/conversation/${conversationId}`
        );

        if (!response.ok) {
            throw new Error("Unable to load conversation history.");
        }

        const data = await response.json();

        conversationHistory = data.history || [];

        conversationHistory.forEach(message => {
            const className = message.role === "user"
                ? "user-message"
                : "bot-message";

            addMessage(message.content, className);
        });

        console.log("Conversation history loaded successfully.");

        // Mark history loading as complete
        historyLoaded = true;
        sendButton.disabled = false;

    } catch (error) {
        console.error("Conversation loading error:", error);

        // Allow chatting even if history loading fails
        historyLoaded = true;
        sendButton.disabled = false;
    }
}


// Display a message in the chat window
function addMessage(message, className) {
    const messageDiv = document.createElement("div");

    messageDiv.className = `message ${className}`;

    if (className === "bot-message" && typeof marked !== "undefined") {
        const rawHtml = marked.parse(message);
        const safeHtml = DOMPurify.sanitize(rawHtml);
        messageDiv.innerHTML = safeHtml;
    } else {
        messageDiv.textContent = message;
    }

    chatMessages.appendChild(messageDiv);

    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// Send question to FastAPI
async function sendMessage() {

    if (!historyLoaded) {
        addMessage("Please wait while your conversation loads.", "bot-message");
        return;
    }

    const question = userInput.value.trim();

    if (!question) return;

    addMessage(question, "user-message");

    userInput.value = "";
    sendButton.disabled = true;
    sendButton.textContent = "Thinking...";

    try {
        const response = await fetch(API_URL, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                question: question,
                history: conversationHistory,
                conversation_id: conversationId
            })
        });

        if (!response.ok) {
            throw new Error("Unable to get a response from the server.");
        }

        const data = await response.json();

        // Save user question
        conversationHistory.push({
            role: "user",
            content: question
        });

        // Display AI answer
        addMessage(data.answer, "bot-message");

        // Save assistant response
        conversationHistory.push({
            role: "assistant",
            content: data.answer
        });

        // Display query type
        if (data.question_type) {
            addMessage(
                `Query Type: ${data.question_type}`,
                "info-message"
            );
        }

        // Display SQL results
        if (data.sql_results && data.sql_results.length > 0) {
            addMessage(
                "Database Results:\n" +
                JSON.stringify(data.sql_results, null, 2),
                "info-message"
            );
        }

        // Display retrieved products
        if (data.retrieved_products && data.retrieved_products.length > 0) {
            const productDetails = data.retrieved_products
                .map(product =>
                    `Product ID: ${product.product_id} | Similarity: ${product.similarity_score.toFixed(3)}`
                )
                .join("\n");

            addMessage(
                "Retrieved Products:\n" + productDetails,
                "info-message"
            );
        }

    } catch (error) {
        addMessage(
            "Sorry, something went wrong. Please check whether the backend server is running.",
            "bot-message"
        );

        console.error(error);

    } finally {
        sendButton.disabled = false;
        sendButton.textContent = "Send";
        userInput.focus();
    }
}

// Send button click
sendButton.addEventListener("click", sendMessage);

// Press Enter to send
userInput.addEventListener("keydown", function(event) {
    if (event.key === "Enter") {
        sendMessage();
    }
});

// Restore conversation when the page loads
loadConversation();