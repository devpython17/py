import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// Vite configuration file
// defineConfig tells Vite: use the React plugin so JSX works in .jsx/.js files
export default defineConfig({
  plugins: [react()],
})
