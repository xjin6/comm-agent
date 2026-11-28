# Communication Research Agent Website

This branch contains the Vite website for
[`xjin6/comm-agent`](https://github.com/xjin6/comm-agent). GitHub Pages serves the
built site under `/comm-agent/`.

## Local setup

Keep this `website` worktree inside the `main` checkout. From the root of the
`main` checkout, add the existing local branch with:

```bash
git worktree add website website
```

If the branch exists only on the remote in a fresh clone, use:

```bash
git fetch origin
git worktree add --track -b website website origin/website
```

The resulting layout is:

```text
comm-agent/             # main worktree; agent source and skill READMEs
└── website/            # website worktree; this branch
```

`website/` is a linked worktree, not content on `main`. Do not run broad staging
commands such as `git add .` from the `main` worktree. To keep it out of local
status output, add `/website/` to the main worktree's `.git/info/exclude`.

Install dependencies and build from the website worktree:

```bash
npm ci
npm run build
```

`npm run build` first runs `scripts/fetch-skills.mjs`, then TypeScript and Vite.
The generator reads the local `main` worktree and rewrites:

- `src/data/skills.json` from `general-skill/skill-*/README.md`
- `src/data/structure.txt` from the root README's `## Structure` code block

The default agent root is the parent of the website worktree. For another
layout, point to the `main` checkout explicitly:

```bash
AGENT_ROOT=/absolute/path/to/comm-agent npm run build
```

Missing source files or malformed metadata fail the build. There is deliberately
no stale-data or network fallback.

For local development, generate the data once before starting Vite:

```bash
npm run fetch-skills
npm run dev
```

Preview a production build with:

```bash
npm run preview
```

`npm run lint` is available as a separate development check; it is not part of
the production build or deployment workflow.

The default Vite base path is `/comm-agent/`. Override it only when testing or
deploying at a different path:

```bash
VITE_BASE_PATH=/ npm run build
```

## Deployment

The `main` branch owns `.github/workflows/website.yml`. A relevant push to
`main` calls the reusable `.github/workflows/deploy.yml` from this `website`
branch. The reusable workflow checks out the website as `site/`, checks out the
agent catalog from `main` as `agent/`, sets `AGENT_ROOT` to that agent checkout,
and uploads only `site/dist` to GitHub Pages. A push to the `website` branch can
also run the reusable workflow directly.

The generated site contains public skill metadata and the root README's project
structure only. It must not publish `your-project/`, skill scripts, cookies,
tokens, or other repository contents.
