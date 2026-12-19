import { createRoot } from "react-dom/client";
import App from "./App.jsx";
import "./App.css";

// StrictMode is left out on purpose: in development it runs effects twice,
// which would show every GET request twice in the Flask console.
createRoot(document.getElementById("root")).render(<App />);
