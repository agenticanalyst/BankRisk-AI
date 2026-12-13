/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{js,ts,jsx,tsx}'],
  theme: {
    extend: {
      fontFamily: {
        sans: ['Inter', 'system-ui', '-apple-system', 'BlinkMacSystemFont', 'Segoe UI', 'Roboto', 'sans-serif'],
      },
      colors: {
        canvas: '#F1F5FB',
        navy: {
          DEFAULT: '#173B67',
          50: '#EBF0F7',
          100: '#D7E1EF',
          200: '#AFC3DF',
          300: '#87A5CF',
          400: '#5F87BF',
          500: '#2E5D8F',
          600: '#173B67',
          700: '#112D4E',
          800: '#0B1F35',
          900: '#06111C',
        },
        brand: {
          blue: '#2563EB',
          navy: '#173B67',
          indigo: '#6366F1',
          teal: '#0D9488',
          lightblue: '#EFF6FF',
          lightindigo: '#EEF2FF',
          green: '#16A34A',
          orange: '#F59E0B',
          red: '#DC2626',
          border: '#E2E8F0',
        },
      },
      boxShadow: {
        'xs': '0 1px 2px 0 rgba(15, 23, 42, 0.04)',
        'card': '0 1px 3px 0 rgba(15, 23, 42, 0.05), 0 1px 2px -1px rgba(15, 23, 42, 0.05)',
        'card-hover': '0 10px 25px -5px rgba(23, 59, 103, 0.08), 0 8px 10px -6px rgba(23, 59, 103, 0.04)',
        'glow-blue': '0 0 20px -3px rgba(37, 99, 235, 0.25)',
        'glow-indigo': '0 0 20px -3px rgba(99, 102, 241, 0.25)',
      },
    },
  },
  plugins: [],
};
