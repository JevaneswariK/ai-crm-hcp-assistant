import React, { useState } from "react";
import { useDispatch } from "react-redux";
import { updateInteraction } from "../../redux/interactionSlice";
import { addMessage } from "../../redux/chatSlice";
import API from "../../services/api";
import ChatMessages from "./ChatMessages";

export default function AIAssistant() {
  const [input, setInput] = useState("");
  const dispatch = useDispatch();

  const send = async () => {
    if (!input.trim()) return;

    // User message
    dispatch(addMessage({ sender: "user", text: input }));

    try {
      const res = await API.post("/chat", {
        message: input,
      });

      const data = res.data;
      console.log("Backend Response:", data);

      // FORM UPDATE
      if (data.action === "fill_form" || data.action === "update_form") {
        let updatedFields = { ...data.fields };

        // Sentiment → Emoji
        if (updatedFields.sentiment) {
          const s = updatedFields.sentiment.toLowerCase();

          if (s.includes("positive")) updatedFields.sentiment = "😊";
          else if (s.includes("neutral")) updatedFields.sentiment = "😐";
          else if (s.includes("negative")) updatedFields.sentiment = "😞";
        }

        dispatch(updateInteraction(updatedFields));

        dispatch(addMessage({
          sender: "ai",
          text:
            data.action === "update_form"
              ? "✏️ Interaction updated"
              : "✅ Interaction logged successfully",
        }));
      }

      //  Missing fields
      else if (data.action === "highlight_missing") {
        dispatch(addMessage({
          sender: "ai",
          text: `⚠️ Missing fields: ${
            data.missing_fields?.length
              ? data.missing_fields.join(", ")
              : "None"
          }`,
        }));
      }

      //  Suggestion ( FIXED)
      else if (data.action === "suggestion") {
        let suggestionText =
          typeof data.suggestion === "string"
            ? data.suggestion
            : JSON.stringify(data.suggestion);

        dispatch(addMessage({
          sender: "ai",
          text: `💡 ${suggestionText}`,
        }));
      }

      //  Summary (FIXED)
      else if (data.action === "summary") {
        let summaryText =
          typeof data.summary === "string"
            ? data.summary
            : JSON.stringify(data.summary);

        dispatch(addMessage({
          sender: "ai",
          text: `📝 ${summaryText}`,
        }));
      }

      // Default fallback
      else {
        dispatch(addMessage({
          sender: "ai",
          text: data.message || "Done",
        }));
      }

    } catch (err) {
      dispatch(addMessage({
        sender: "ai",
        text: "❌ Backend error. Check server.",
      }));
    }

    setInput("");
  };

  return (
    <div className="chat-panel">
      <h2>🤖 AI Assistant</h2>

      <ChatMessages />

      <textarea
        value={input}
        onChange={(e) => setInput(e.target.value)}
        placeholder="Describe interaction..."
      />

      <button onClick={send}>Send</button>
    </div>
  );
}