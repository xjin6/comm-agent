/**
 * Generates website data from a local checkout of xjin6/comm-agent.
 *
 * Set AGENT_ROOT explicitly, or keep the agent checkout as the parent of this
 * website worktree/checkout.
 */

import { readFileSync, readdirSync, writeFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const SCRIPT_DIR = dirname(fileURLToPath(import.meta.url));
const WEBSITE_ROOT = resolve(SCRIPT_DIR, "..");
const AGENT_ROOT = resolve(process.env.AGENT_ROOT || join(WEBSITE_ROOT, ".."));
const SKILLS_DIR = join(AGENT_ROOT, "general-skill");
const AGENT_README = join(AGENT_ROOT, "README.md");
const DATA_DIR = join(WEBSITE_ROOT, "src", "data");

function readOptional(path) {
  try {
    return readFileSync(path, "utf8");
  } catch (error) {
    if (error?.code === "ENOENT") return "";
    throw error;
  }
}

function nameFromSlug(slug) {
  return slug
    .replace(/^skill-/, "")
    .replace(/-/g, " ")
    .replace(/\b\w/g, (letter) => letter.toUpperCase());
}

function firstParagraph(lines, startIndex) {
  const paragraph = [];
  for (let index = startIndex; index < lines.length; index += 1) {
    const trimmed = lines[index].trim();
    if (!paragraph.length && !trimmed) continue;
    if (!trimmed || /^(#|>|\||!|---$)/.test(trimmed)) {
      if (paragraph.length) break;
      continue;
    }
    paragraph.push(trimmed);
  }
  return paragraph.join(" ");
}

function frontmatterDescription(text) {
  const frontmatter = text.match(/^---\s*\r?\n([\s\S]*?)\r?\n---/m)?.[1];
  if (!frontmatter) return "";

  const lines = frontmatter.split(/\r?\n/);
  const descriptionIndex = lines.findIndex((line) => /^description\s*:/.test(line));
  if (descriptionIndex === -1) return "";

  const firstLine = lines[descriptionIndex].replace(/^description\s*:\s*/, "").trim();
  if (firstLine && firstLine !== ">" && firstLine !== "|") return firstLine;

  const description = [];
  for (let index = descriptionIndex + 1; index < lines.length; index += 1) {
    if (/^[A-Za-z0-9_-]+\s*:/.test(lines[index])) break;
    const trimmed = lines[index].trim();
    if (trimmed) description.push(trimmed);
  }
  return description.join(" ");
}

function parseSkill(slug, readmeText, skillText) {
  const sourceText = readmeText || skillText.replace(/^---\r?\n[\s\S]*?\r?\n---(?:\r?\n|$)/, "");
  const lines = sourceText.split(/\r?\n/);
  const titleIndex = lines.findIndex((line) => line.startsWith("# "));
  const metaIndex = lines.findIndex((line) => /^>\s+\*\*v/.test(line));
  const metaLine = metaIndex === -1 ? "" : lines[metaIndex];

  const name = titleIndex === -1
    ? nameFromSlug(slug)
    : lines[titleIndex].replace(/^#\s+/, "").trim() || nameFromSlug(slug);
  const version = metaLine.match(/\*\*(v[\d.]+)\*\*/)?.[1] || "v0.1.0";
  const lastUpdate = metaLine.match(/Updated\s+([\d-]+)/)?.[1] || "";
  const category = metaLine.match(/`([^`]+)`/)?.[1] || "tool";

  const descriptionStart = metaIndex !== -1
    ? metaIndex + 1
    : titleIndex !== -1
      ? titleIndex + 1
      : 0;
  const description = firstParagraph(lines, descriptionStart)
    || frontmatterDescription(skillText);

  const authors = [];
  const authorIndex = lines.findIndex((line) => /^##\s+Authors?\s*$/.test(line));
  if (authorIndex !== -1) {
    for (let index = authorIndex + 1; index < lines.length; index += 1) {
      if (lines[index].startsWith("## ")) break;
      const handle = lines[index].match(/\(@([\w-]+)\)/)?.[1];
      if (handle) authors.push(`@${handle}`);
    }
  }

  return {
    slug,
    name,
    version,
    category,
    description,
    author: authors.join(", "),
    lastUpdate,
  };
}

function main() {
  let entries;
  let agentReadme;
  try {
    entries = readdirSync(SKILLS_DIR, { withFileTypes: true });
    agentReadme = readFileSync(AGENT_README, "utf8");
  } catch (error) {
    throw new Error(
      `Could not read the comm-agent checkout at ${AGENT_ROOT}. ` +
      `Set AGENT_ROOT to a checkout containing general-skill/ and README.md. ${error.message}`
    );
  }

  const skillSlugs = entries
    .filter((entry) => entry.isDirectory() && entry.name.startsWith("skill-"))
    .map((entry) => entry.name)
    .sort((left, right) => left.localeCompare(right));

  if (!skillSlugs.length) {
    throw new Error(`No skill-* directories found in ${SKILLS_DIR}.`);
  }

  const skills = skillSlugs.map((slug) => {
    const skillDir = join(SKILLS_DIR, slug);
    const readmeText = readOptional(join(skillDir, "README.md"));
    const skillText = readOptional(join(skillDir, "SKILL.md"));
    if (!readmeText && !skillText) {
      throw new Error(`${slug} has neither README.md nor SKILL.md.`);
    }
    return parseSkill(slug, readmeText, skillText);
  });

  const structure = agentReadme.match(
    /## Structure\s*```[^\r\n]*\r?\n([\s\S]*?)```/
  )?.[1]?.trimEnd();
  if (!structure) {
    throw new Error(`Could not find the "## Structure" code block in ${AGENT_README}.`);
  }

  writeFileSync(
    join(DATA_DIR, "skills.json"),
    `${JSON.stringify(skills, null, 2)}\n`,
    "utf8"
  );
  writeFileSync(join(DATA_DIR, "structure.txt"), `${structure}\n`, "utf8");

  console.log(`Generated ${skills.length} skills from ${SKILLS_DIR}`);
  skills.forEach((skill) => {
    const details = [skill.author, skill.lastUpdate].filter(Boolean).join(" — ");
    console.log(
      `  • ${skill.name} ${skill.version} [${skill.category}]${details ? ` — ${details}` : ""}`
    );
  });
  console.log(`Generated project structure from ${AGENT_README}`);
}

try {
  main();
} catch (error) {
  console.error(`[fetch-skills] ${error instanceof Error ? error.message : error}`);
  process.exit(1);
}
