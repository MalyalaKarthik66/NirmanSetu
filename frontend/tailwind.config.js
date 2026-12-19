/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{js,ts,jsx,tsx}'],
  theme: {
    extend: {
      colors: {
        ivory: '#F7F5EE',
        parchment: '#FAF8F1',
        civic: {
          900: '#14261E',
          800: '#1F3A2D',
          700: '#2A4F3D',
          600: '#3B6A53',
          100: '#E4F0E8',
          50: '#F1F6F2',
        },
        borderwarm: '#E2DDD0',
        ink: '#1D1E1A',
        muted: '#5E6157',
      },
      fontFamily: {
        serif: ['"Newsreader"', 'Georgia', 'serif'],
        sans: ['"Plus Jakarta Sans"', 'Inter', 'system-ui', 'sans-serif'],
        mono: ['"JetBrains Mono"', 'ui-monospace', 'monospace'],
      },
    },
  },
  plugins: [],
};
