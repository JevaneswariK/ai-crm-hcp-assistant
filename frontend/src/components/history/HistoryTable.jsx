import React, { useEffect, useState } from "react";
import API from "../../services/api";

export default function HistoryTable() {
  const [data, setData] = useState([]);

  const fetchData = () => {
    API.get("/interactions")
      .then((res) => {
        console.log("History:", res.data); // 🔍 debug
        setData(res.data);
      })
      .catch((err) => console.log("Error:", err));
  };

  useEffect(() => {
    fetchData();

    //  AUTO REFRESH every 2 sec
    const interval = setInterval(fetchData, 2000);

    return () => clearInterval(interval);
  }, []);

  return (
    <div className="history-panel">
      <h2>Interaction History</h2>

      <table>
        <thead>
          <tr>
            <th>HCP</th>
            <th>Type</th>
            <th>Product</th>
            <th>Sentiment</th>
            <th>Date</th>
          </tr>
        </thead>

        <tbody>
          {data.length === 0 ? (
            <tr>
              <td colSpan="5">No data</td>
            </tr>
          ) : (
            data.map((item, i) => (
              <tr key={i}>
                <td>{item.hcp_name}</td>
                <td>{item.interaction_type}</td>
                <td>{item.products}</td>
                <td>{item.sentiment || "-"}</td>
                <td>{item.date || "-"}</td>
              </tr>
            ))
          )}
        </tbody>
      </table>
    </div>
  );
}