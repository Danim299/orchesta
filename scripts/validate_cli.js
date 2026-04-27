#!/usr/bin/env node
/**
 * Validates that the SKILLS array in bin/orchesta.js matches skill files on disk.
 * Fails if a skill is listed but has no .md file, or a .md file exists but is not listed.
 */
const fs = require('fs');
const path = require('path');

const root = path.join(__dirname, '..');
const skillsDir = path.join(root, 'skills');
const cliSrc = fs.readFileSync(path.join(root, 'bin', 'orchesta.js'), 'utf8');

const match = cliSrc.match(/const SKILLS = \[([\s\S]*?)\];/);
if (!match) {
  console.error('Could not find SKILLS array in bin/orchesta.js');
  process.exit(1);
}

const listed = match[1]
  .split('\n')
  .map((l) => l.trim().replace(/^'|',?$/g, ''))
  .filter(Boolean);

const errors = [];

for (const skill of listed) {
  const file = path.join(skillsDir, `${skill}.md`);
  if (!fs.existsSync(file)) {
    errors.push(`Listed in CLI but file missing: skills/${skill}.md`);
  }
}

function walkDir(dir) {
  const entries = fs.readdirSync(dir, { withFileTypes: true });
  const files = [];
  for (const e of entries) {
    if (e.isDirectory()) {
      files.push(...walkDir(path.join(dir, e.name)));
    } else if (e.name.endsWith('.md')) {
      files.push(path.join(dir, e.name));
    }
  }
  return files;
}

const onDisk = walkDir(skillsDir).map((f) =>
  path.relative(skillsDir, f).replace(/\\/g, '/').replace(/\.md$/, '')
);

for (const file of onDisk) {
  if (!listed.includes(file)) {
    errors.push(`Skill file exists but not listed in CLI: skills/${file}.md`);
  }
}

if (errors.length > 0) {
  console.error(`CLI validation failed (${errors.length} error(s)):\n`);
  for (const e of errors) console.error(`  ${e}`);
  process.exit(1);
}

console.log(`CLI validated: ${listed.length} skills in sync with disk.`);
