import React, { useEffect } from "react";
import { useSelector, useDispatch } from "react-redux";
import { updateInteraction } from "../../redux/interactionSlice";

export default function InteractionForm() {
  const data = useSelector((state) => state.interaction);
  const dispatch = useDispatch();

  // Set default date & time ONLY if empty
  useEffect(() => {
    if (!data.date || !data.time) {
      const now = new Date();

      dispatch(
        updateInteraction({
          date: now.toISOString().split("T")[0],
          time: now.toTimeString().slice(0, 5),
        })
      );
    }
  }, [dispatch, data.date, data.time]);

  return (
    <div className="form-panel">
      <h2>Log HCP Interaction</h2>

      {/* HCP NAME */}
      <label>HCP Name</label>
      <input value={data.hcp_name || ""} readOnly />

      {/* ✅ NEW: INTERACTION TYPE */}
      <label>Interaction Type</label>
      <select
        value={data.interaction_type || ""}
        onChange={(e) =>
          dispatch(updateInteraction({ interaction_type: e.target.value }))
        }
      >
        <option value="">Select Type</option>
        <option value="Meeting">Meeting</option>
        <option value="Call">Call</option>
        <option value="Visit">Visit</option>
      </select>

      {/* PRODUCTS */}
      <label>Products</label>
      <input value={data.products || ""} readOnly />

      {/* DATE */}
      <label>Date</label>
      <input
        type="date"
        value={data.date || ""}
        onChange={(e) =>
          dispatch(updateInteraction({ date: e.target.value }))
        }
      />

      {/* TIME */}
      <label>Time</label>
      <input
        type="time"
        value={data.time || ""}
        onChange={(e) =>
          dispatch(updateInteraction({ time: e.target.value }))
        }
      />

      {/* SENTIMENT */}
      <label>Sentiment</label>
      <div className="sentiment-box">
        {["😊", "😐", "😞"].map((emoji) => (
          <button
            key={emoji}
            type="button"
            className={`emoji ${
              data.sentiment === emoji ? "active" : ""
            }`}
            onClick={() =>
              dispatch(updateInteraction({ sentiment: emoji }))
            }
          >
            {emoji}
          </button>
        ))}
      </div>

      {/* MATERIALS */}
      <label>Materials</label>
      <input value={data.materials || ""} readOnly />
    </div>
  );
}