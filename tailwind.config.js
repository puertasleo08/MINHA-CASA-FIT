/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./*.html",
    "./assets/js/**/*.js"
  ],
  theme: {
    extend: {
      colors: {
        ink: '#1E293B',
        brand: {
          bg: '#F8FAFC',
          orange: '#EA580C',
          amber: '#FF9900',
          card: '#FFFFFF',
          border: '#E2E8F0',
          muted: '#475569',
          dim: '#64748B'
        }
      },
      fontFamily: {
        sans: ['Inter', 'system-ui', 'sans-serif'],
        display: ['Montserrat', 'Inter', 'system-ui', 'sans-serif']
      },
      boxShadow: {
        soft: '0 1px 2px rgba(15, 23, 42, 0.04), 0 10px 30px -14px rgba(15, 23, 42, 0.16)',
        cta: '0 10px 24px -10px rgba(234, 88, 12, 0.55)',
        'cta-lg': '0 16px 36px -14px rgba(234, 88, 12, 0.6)',
        emerald: '0 1px 2px rgba(15, 23, 42, 0.04), 0 14px 32px -16px rgba(16, 185, 129, 0.45)',
        lift: '0 20px 40px -24px rgba(15, 23, 42, 0.35)'
      },
      backgroundImage: {
        'brand-gradient': 'linear-gradient(135deg, #FF9900 0%, #EA580C 100%)',
        'ink-gradient': 'linear-gradient(160deg, #1E293B 0%, #0F172A 100%)'
      }
    }
  },
  plugins: []
};
