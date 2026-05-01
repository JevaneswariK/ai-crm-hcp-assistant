import React, { useState } from "react";
import InteractionForm from "../components/form/InteractionForm";
import AIAssistant from "../components/chat/AIAssistant";
import HistoryTable from "../components/history/HistoryTable";

export default function Dashboard() {
  const [showHistory, setShowHistory] = useState(false);

  return (
    <div className="dashboard">
      <InteractionForm />
      <AIAssistant />

      {/* BUTTON */}
      <button
        onClick={() => setShowHistory(!showHistory)}
        className="history-btn"
      >
        {showHistory ? "Hide History" : "View History"}
      </button>

      {/* CONDITIONAL RENDER */}
      {showHistory && <HistoryTable />}
    </div>
  );
}