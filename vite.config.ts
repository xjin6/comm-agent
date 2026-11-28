import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import tailwindcss from '@tailwindcss/vite'
import { execFileSync } from 'node:child_process'
import { existsSync } from 'node:fs'
import { join } from 'node:path'

const agentRoot = process.env.AGENT_ROOT || '..'
const checkouts = existsSync(join(agentRoot, '.git')) ? ['.', agentRoot] : ['.']
const timestamps = checkouts.map(cwd => Number(execFileSync('git', ['log', '-1', '--format=%ct'], { cwd })))
const lastUpdated = new Date(Math.max(...timestamps) * 1000).toLocaleDateString('en-US', {
  year: 'numeric', month: 'long', day: 'numeric', timeZone: 'UTC',
})
const configuredBase = process.env.VITE_BASE_PATH || '/comm-agent/'
const base = configuredBase === '/'
  ? '/'
  : `/${configuredBase.replace(/^\/+|\/+$/g, '')}/`

export default defineConfig({
  base,
  plugins: [react(), tailwindcss()],
  define: {
    __LAST_UPDATED__: JSON.stringify(lastUpdated),
  },
})
