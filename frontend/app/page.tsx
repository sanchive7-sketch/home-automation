"use client";

import { useEffect, useState } from "react";

type Prediction = {
  intent: string;
  confidence: number;
  decision: string;
};

export default function Home() {
  const [data, setData] = useState<Prediction | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const fetchPrediction = async () => {
      try {
        const res = await fetch("http://127.0.0.1:8000/predict", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            power_w: 1200,
            motion: 1,
            door_recent: 0,
            manual_override: 0,
            sleep_window: 0,
            hour: 21,
            temp_inside: 24,
            temp_outside: 18
          })
        });

        const result = await res.json();
        setData(result);
        setError(null);
      } catch {
        setError("Backend not reachable");
      }
    };

    fetchPrediction();
    const interval = setInterval(fetchPrediction, 5000);
    return () => clearInterval(interval);
  }, []);

  return (
    <main className="container">
      <h1>🏠 AI Home Intent Detection</h1>

      {error && <p className="error">{error}</p>}

      {data ? (
        <div className="card">
          <div className="row">
            <span>Intent</span>
            <strong>{data.intent}</strong>
          </div>

          <div className="row">
            <span>Decision</span>
            <strong>{data.decision}</strong>
          </div>

          <div className="row">
            <span>Confidence</span>
            <strong>{Math.round(data.confidence * 100)}%</strong>
          </div>

          <div className="progress">
            <div
              className="bar"
              style={{ width: `${data.confidence * 100}%` }}
            />
          </div>

          <p className="status">● Live AI monitoring</p>
        </div>
      ) : (
        <p>Loading AI predictions...</p>
      )}
    </main>
  );
}
