function ChatMessage({ role, content }) {
  const isUser = role === "user";

  return (
    <div className={`chat-message ${isUser ? "chat-message-user" : "chat-message-assistant"}`}>
      {!isUser && <div className="chat-avatar">⚡</div>}
      <div className="chat-bubble">{content}</div>
    </div>
  );
}

export default ChatMessage;