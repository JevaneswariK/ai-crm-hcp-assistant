import React from "react";
import { useSelector } from "react-redux";

export default function ChatMessages() {
  const messages = useSelector((state) => state.chat?.messages || []);

  return (
    <div className="chat-box">
      {messages.map((msg, i) => (
        <div key={i} className={msg.sender}>
          <div className="bubble">{msg.text}</div>
        </div>
      ))}
    </div>
  );
}