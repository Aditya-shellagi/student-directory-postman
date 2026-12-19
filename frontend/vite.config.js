import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

export default defineConfig({
  plugins: [react()],
  // Variables starting with VITE_ or DEMO_ are readable in the browser code
  // through import.meta.env (e.g. VITE_API_URL, DEMO_BUGS).
  envPrefix: ["VITE_", "DEMO_"],
  server: {
    port: 5173,
    // Fail instead of silently moving to 5174: the backend only allows CORS from 5173.
    strictPort: true,
  },
});
