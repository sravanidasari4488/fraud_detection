/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
             colors: {
         quantum: {
           primary: '#00d4ff',
           secondary: '#4ecdc4',
           accent: '#ff6b6b',
           dark: '#0c0c0c',
           darker: '#1a1a2e',
           darkest: '#16213e',
         },
         border: 'hsl(var(--border))',
       },
      animation: {
        'pulse-slow': 'pulse 3s cubic-bezier(0.4, 0, 0.6, 1) infinite',
        'glow': 'glow 2s ease-in-out infinite alternate',
        'ripple': 'ripple 2s infinite',
        'float': 'float 6s ease-in-out infinite',
      },
      keyframes: {
        glow: {
          '0%': { filter: 'drop-shadow(0 0 10px #00d4ff)' },
          '100%': { filter: 'drop-shadow(0 0 20px #00d4ff) drop-shadow(0 0 30px #ff6b6b)' },
        },
        ripple: {
          '0%': { transform: 'scale(1)', opacity: '1' },
          '100%': { transform: 'scale(1.5)', opacity: '0' },
        },
        float: {
          '0%, 100%': { transform: 'translateY(0px)' },
          '50%': { transform: 'translateY(-10px)' },
        }
      }
    },
  },
  plugins: [],
}
