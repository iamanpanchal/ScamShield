import type { Config } from 'tailwindcss'

export default {
  content: ['./index.html', './src/**/*.{ts,tsx}'],
  theme: {
    extend: {
      colors: {
        navy: {
          950: '#050814',
          900: '#070B1A',
          850: '#0B1126',
          800: '#101836',
          700: '#18244D',
        },
        cobalt: {
          600: '#2A429D',
          500: '#3D5BFF',
          400: '#5C7CFA',
          300: '#8DA4FF',
        },
        violet: {
          500: '#6D5BFF',
          400: '#8C7BFF',
        },
      },
      fontFamily: {
        sans: ['"Plus Jakarta Sans"', 'Inter', 'system-ui', 'sans-serif'],
        serif: ['"Instrument Serif"', 'Georgia', 'serif'],
        mono: ['"JetBrains Mono"', 'monospace'],
      },
      boxShadow: {
        glow: '0 0 36px -6px rgba(92, 124, 250, 0.5)',
        'glow-sm': '0 0 20px -4px rgba(92, 124, 250, 0.45)',
        panel: '0 24px 60px -15px rgba(2, 6, 23, 0.75)',
      },
      animation: {
        'spin-slow': 'spin 90s linear infinite',
        'spin-reverse-slow': 'spin-reverse 120s linear infinite',
        float: 'float 7s ease-in-out infinite',
      },
      keyframes: {
        'spin-reverse': {
          from: { transform: 'rotate(360deg)' },
          to: { transform: 'rotate(0deg)' },
        },
        float: {
          '0%, 100%': { transform: 'translateY(0px)' },
          '50%': { transform: 'translateY(-6px)' },
        },
      },
    },
  },
  plugins: [],
} satisfies Config
