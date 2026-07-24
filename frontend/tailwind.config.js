/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        ink: "#17211b",
        field: "#f4f2ec",
        garuda: "#0f766e",
        warning: "#b45309",
        evidence: "#365314"
      },
      boxShadow: {
        panel: "0 1px 2px rgba(23, 33, 27, 0.08)"
      }
    }
  },
  plugins: []
};

