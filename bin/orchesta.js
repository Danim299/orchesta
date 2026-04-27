#!/usr/bin/env node

const https = require('https');
const fs = require('fs');
const path = require('path');
const readline = require('readline');

const REPO = 'Danim299/orchesta';
const BRANCH = 'main';

const SKILLS = [
  'general-director',
  'hr/hr-director',
  'hr/recruitment',
  'hr/personnel-admin',
  'hr/training-development',
  'hr/labor-relations',
  'hr/risk-prevention',
  'hr/compensation',
  'hr/culture-engagement',
  'hr/people-analytics',
  'it/it-director',
  'it/infrastructure-cloud',
  'it/devops-platform',
  'it/software-engineering',
  'it/architecture-standards',
  'it/cybersecurity',
  'it/data-ai',
  'it/it-support-operations',
  'finance/finance-director',
  'finance/accounting',
  'finance/treasury',
  'finance/fpa',
  'finance/tax',
  'finance/management-control',
  'finance/audit',
  'finance/compliance-risk',
  'finance/billing-accounts',
  'legal/legal-director',
  'legal/legal-counsel',
  'legal/legal-tech',
  'legal/compliance',
  'legal/contracts',
  'legal/data-protection',
  'legal/intellectual-property',
  'legal/litigation',
  'legal/legal-analytics',
];

function fetchRaw(url) {
  return new Promise((resolve, reject) => {
    https.get(url, (res) => {
      if (res.statusCode === 301 || res.statusCode === 302) {
        fetchRaw(res.headers.location).then(resolve).catch(reject);
        return;
      }
      if (res.statusCode === 404) {
        reject(new Error('not_found'));
        return;
      }
      if (res.statusCode !== 200) {
        reject(new Error(`HTTP ${res.statusCode}`));
        return;
      }
      let data = '';
      res.on('data', (chunk) => (data += chunk));
      res.on('end', () => resolve(data));
    }).on('error', reject);
  });
}

function stripFrontmatter(content) {
  if (content.startsWith('---')) {
    const match = content.match(/^---\n[\s\S]*?\n---\n/);
    if (match) return content.slice(match[0].length).trim();
  }
  return content.trim();
}

function confirm(question) {
  return new Promise((resolve) => {
    const rl = readline.createInterface({
      input: process.stdin,
      output: process.stdout,
    });
    rl.question(question, (ans) => {
      rl.close();
      resolve(ans.trim().toLowerCase().startsWith('y'));
    });
  });
}

async function cmdAdd(skillPath) {
  if (!skillPath) {
    console.error('Error: skill path required.');
    console.error('  npx orchesta add it/software-engineering');
    process.exit(1);
  }

  const url = `https://raw.githubusercontent.com/${REPO}/${BRANCH}/skills/${skillPath}.md`;

  process.stdout.write(`Fetching ${skillPath}... `);
  let raw;
  try {
    raw = await fetchRaw(url);
    console.log('done.');
  } catch (err) {
    console.log('');
    if (err.message === 'not_found') {
      console.error(`Skill not found: ${skillPath}`);
      console.error('Run "npx orchesta list" to see available skills.');
    } else {
      console.error(`Failed to fetch skill: ${err.message}`);
    }
    process.exit(1);
  }

  const content = stripFrontmatter(raw);
  const target = path.join(process.cwd(), 'CLAUDE.md');

  if (fs.existsSync(target)) {
    const ok = await confirm('CLAUDE.md already exists. Overwrite? [y/N] ');
    if (!ok) {
      console.log('Aborted.');
      process.exit(0);
    }
  }

  fs.writeFileSync(target, content, 'utf8');
  console.log(`Installed -> ${target}`);
}

function cmdList() {
  const groups = {};
  for (const skill of SKILLS) {
    const parts = skill.split('/');
    const group = parts.length > 1 ? parts[0] : 'general';
    if (!groups[group]) groups[group] = [];
    groups[group].push(skill);
  }

  for (const [group, skills] of Object.entries(groups)) {
    console.log(`\n${group.toUpperCase()}`);
    for (const s of skills) {
      console.log(`  npx orchesta add ${s}`);
    }
  }
  console.log('');
}

function printHelp() {
  console.log('Usage:');
  console.log('  npx orchesta add <skill>   Install a skill as CLAUDE.md in the current directory');
  console.log('  npx orchesta list          List all available skills');
  console.log('');
  console.log('Examples:');
  console.log('  npx orchesta add it/software-engineering');
  console.log('  npx orchesta add finance/audit');
  console.log('  npx orchesta add hr/recruitment');
}

const [, , cmd, ...args] = process.argv;

switch (cmd) {
  case 'add':
    cmdAdd(args[0]).catch((err) => {
      console.error(err.message);
      process.exit(1);
    });
    break;
  case 'list':
    cmdList();
    break;
  default:
    printHelp();
}
