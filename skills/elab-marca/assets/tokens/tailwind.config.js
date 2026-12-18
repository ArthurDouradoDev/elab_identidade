// eLab USP: tema Tailwind v3. Fonte: guia de marca, seção 12.3
module.exports = {
  theme: {
    extend: {
      colors: {
        ink: { DEFAULT: "#141313", 2: "#1D1C1C", 3: "#2A2929", deep: "#0F0E0E" },
        volt: { DEFAULT: "#C6FF34", hover: "#D4FF66", press: "#B3EB1F" },
        violet: { DEFAULT: "#8C52FF", ui: "#7A3FF0", hover: "#6C2FE6", press: "#5F24D4" },
        paper: "#F1F1F1", muted: "#9A9898", line: "rgba(241,241,241,.12)",
        positive: "#34D399", info: "#38BDF8", warning: "#F59E0B", critical: "#EC4899",
      },
      fontFamily: {
        display: ['"Heading Now"', "Archivo", "system-ui", "sans-serif"],
        caps: ['"Bebas Neue"', '"Archivo Narrow"', "Impact", "sans-serif"],
        sans: ["Montserrat", "system-ui", "sans-serif"],
      },
      borderRadius: { sm: "12px", md: "20px", lg: "28px" },
      screens: { sm: "620px", md: "900px", lg: "1240px", xl: "1440px" },
    },
  },
};
