# Communication Research Agent Website

This branch contains the React and Vite source for the [official website](https://xjin6.github.io/comm-agent/).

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

`main` already ignores the local `website/` directory. Run Git commands from
inside `website/` to commit and push changes to the site.

Install dependencies and build from the website worktree:

```bash
npm ci
npm run build
```

`npm run build` first runs `scripts/fetch-skills.mjs`, then TypeScript and Vite.
The generator reads the local `main` worktree and rewrites:

- `src/data/skills.json` from each `general-skill/skill-*/README.md`, with
  `SKILL.md` as a fallback
- `src/data/structure.txt` from the root README's `## Structure` code block

The default agent root is the parent of the website worktree. For another
layout, point to the `main` checkout explicitly:

```bash
AGENT_ROOT=/absolute/path/to/comm-agent npm run build
```

To publish a new skill, push its directory to `main`. Its README supplies the
title, category, version, authors and date shown on its card. The site also
supports a skill with just `SKILL.md`. A local build previews uncommitted skill
edits; the published site reads the committed catalog.

For local development, generate the data once before starting Vite:

```bash
npm run fetch-skills
npm run dev
```

Preview a production build with:

```bash
npm run preview
```

Run `npm run lint` to check the frontend.

The default Vite base path is `/comm-agent/`. Override it only when testing or
deploying at a different path:

```bash
VITE_BASE_PATH=/ npm run build
```

## Deployment

Pushes that change `general-skill/**`, the root README or the website workflow
on `main` trigger [Sync skills to the website](https://github.com/xjin6/comm-agent/actions/workflows/website.yml).
Pushes to `website` trigger the same build and deployment. The workflow checks
out both branches, generates the catalog and uploads `site/dist` to GitHub Pages.
