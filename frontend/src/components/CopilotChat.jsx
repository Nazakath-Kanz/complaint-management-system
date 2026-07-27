import { useRef, useState } from "react";
import { useDispatch, useSelector } from "react-redux";
import { addMessage, setComplaint, setProcessing } from "../store/complaintSlice";
import { sendMessage, uploadDocument } from "../api/client";
import ChatMessage from "./ChatMessage";

function CopilotChat() {
  const [input, setInput] = useState("");
  const dispatch = useDispatch();
  const fileInputRef = useRef(null);

  const messages = useSelector((state) => state.complaint.messages);
  const complaint = useSelector((state) => state.complaint.complaint);
  const isProcessing = useSelector((state) => state.complaint.isProcessing);

  const handleSend = async () => {
    const trimmed = input.trim();
    if (!trimmed || isProcessing) return;

    dispatch(addMessage({ role: "user", content: trimmed }));
    setInput("");
    dispatch(setProcessing(true));

    try {
      const data = await sendMessage(trimmed, complaint?.id ?? null);
      dispatch(setComplaint(data.complaint));
      dispatch(addMessage({ role: "assistant", content: data.reply }));
    } catch (err) {
      dispatch(
        addMessage({
          role: "assistant",
          content: "Something went wrong processing that. Please try again.",
        })
      );
    } finally {
      dispatch(setProcessing(false));
    }
  };

  const handleFileUpload = async (e) => {
    const file = e.target.files?.[0];
    if (!file || isProcessing) return;

    dispatch(addMessage({ role: "user", content: `Uploaded: ${file.name}` }));
    dispatch(setProcessing(true));

    try {
      const data = await uploadDocument(file, complaint?.id ?? null);
      dispatch(setComplaint(data.complaint));
      dispatch(addMessage({ role: "assistant", content: data.reply }));
    } catch (err) {
      dispatch(
        addMessage({
          role: "assistant",
          content: "I couldn't process that file. Please try a PDF, .txt, or .eml file.",
        })
      );
    } finally {
      dispatch(setProcessing(false));
      e.target.value = "";
    }
  };

  const handleKeyDown = (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      handleSend();
    }
  };

  return (
    <div className="copilot-chat">
      <div className="copilot-header">
        <span className="copilot-icon">🧪</span>
        <div>
          <p className="copilot-title">AIVOA Copilot</p>
          <p className="copilot-subtitle">Drop complaint files or paste text below.</p>
        </div>
      </div>

      <div className="chat-messages">
        {messages.map((msg, idx) => (
          <ChatMessage key={idx} role={msg.role} content={msg.content} />
        ))}
        {isProcessing && (
          <ChatMessage role="assistant" content="Analyzing and extracting details..." />
        )}
      </div>

      <div className="chat-input-area">
        <input
          type="file"
          ref={fileInputRef}
          onChange={handleFileUpload}
          accept=".pdf,.txt,.eml"
          style={{ display: "none" }}
        />
        <button
          className="attach-btn"
          onClick={() => fileInputRef.current?.click()}
          disabled={isProcessing}
        >
          📎
        </button>
        <input
          type="text"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={handleKeyDown}
          placeholder="Type a message or paste a complaint..."
          disabled={isProcessing}
        />
        <button className="send-btn" onClick={handleSend} disabled={isProcessing}>
          ➤
        </button>
      </div>
      <p className="powered-by">POWERED BY LANGGRAPH</p>
    </div>
  );
}

export default CopilotChat;