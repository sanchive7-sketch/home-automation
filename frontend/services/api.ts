export async function getPrediction() {
  const res = await fetch("http://127.0.0.1:8000/predict", {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({
      power_w: 1500,
      motion: Math.random() > 0.5 ? 1 : 0,
      door_recent: Math.random() > 0.7 ? 1 : 0,
      manual_override: 0,
      sleep_window: 0,
      hour: new Date().getHours(),
      temp_inside: 23,
      temp_outside: 20
    })
  });

  if (!res.ok) {
    throw new Error("Backend error");
  }

  return res.json();
}
