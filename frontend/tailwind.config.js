/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{js,ts,jsx,tsx}"],
  theme: {
    extend: {
      colors: {
        sage: {
          50: "#f4f7f4",
          100: "#e4ebe4",
          200: "#c8d7c9",
          300: "#a3bda5",
          400: "#7a9d7d",
          500: "#5c8260",
          600: "#4a6b4e",
          700: "#3d5740",
          800: "#334735",
          900: "#2b3b2e",
        },
        cream: {
          50: "#faf8f4",
          100: "#f5f0e8",
          200: "#ebe3d6",
        },
        shopee: {
          orange: "#ee4d2d",
          yellow: "#f5a623",
        },
      },
      fontFamily: {
        sans: ["Inter", "system-ui", "sans-serif"],
      },
      borderRadius: {
        xl: "1rem",
        "2xl": "1.25rem",
        "3xl": "1.5rem",
      },
    },
  },
  plugins: [],
};
