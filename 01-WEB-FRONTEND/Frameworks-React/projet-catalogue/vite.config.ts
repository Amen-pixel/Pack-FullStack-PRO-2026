import react from '@vitejs/plugin-react';
import { defineConfig } from 'vitest/config';

// Configuration Vite + Vitest (tests dans jsdom, comme en vrai projet React).
export default defineConfig({
  plugins: [react()],
  test: {
    environment: 'jsdom',
    globals: true,
  },
});
