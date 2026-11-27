import {fileURLToPath, URL} from 'node:url';
import {defineConfig} from 'vite';
import react from '@vitejs/plugin-react';

// Docker on Windows does not forward file-change events from the mounted source. vc.py sets
// WATCH_POLLING there, so edits still reach the browser without a restart.
const polling = process.env.WATCH_POLLING === 'true';

export default defineConfig({
  plugins: [react()],
  resolve: {alias: {'@': fileURLToPath(new URL('./src', import.meta.url))}},
  server: {host: '0.0.0.0', port: 3000, watch: polling ? {usePolling: true, interval: 400} : undefined},
});
