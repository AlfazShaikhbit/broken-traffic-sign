import React, { useState } from "react";
import axios from "axios";

function App() {
  const [image, setImage] = useState(null);
  const [detections, setDetections] = useState([]);

  const handleFile = (e) => setImage(e.target.files[0]);

  const handleUpload = async () => {
    const formData = new FormData();
    formData.append("file", image);

    try {
      const res = await axios.post("http://127.0.0.1:8000/detect", formData, {
        headers: { "Content-Type": "multipart/form-data" },
      });
      setDetections(res.data.detections);
    } catch (error) {
      alert("Error connecting to backend. Make sure backend is running.");
      console.error(error);
    }
  };

  return (
    <div style={{ textAlign: "center", padding: "40px" }}>
      <h1>🚦 Automatic Broken Traffic Sign Detector</h1>
      <input type="file" onChange={handleFile} />
      <button onClick={handleUpload}>Detect Automatically</button>
      <div>
        {detections.map((d, i) => (
          <p key={i}>
            {d.class} — Confidence: {d.confidence}%
          </p>
        ))}
      </div>
    </div>
  );
}

export default App;
