#!/usr/bin/env node
// Mechanical citation checks for Theographia. Uses no model effort and no packages.
//
//   node scripts/check-citations.mjs            check every entry in sources/register.json
//   node scripts/check-citations.mjs --articles check every web link used in src/content/docs
//   node scripts/check-citations.mjs --table    rewrite sources/README.md from the register
//
// What the checks prove, and what they do not:
//   Books:   the ISBN exists in the Open Library catalog and its title, publisher and year match the register.
//            This shows the book is real and described correctly. It does NOT show what is on any page.
//   Online:  the page loads and contains the expected text. It does NOT show the page supports a particular claim.
// Exit code is 1 if anything fails, so the script can gate a pull request.

import { readFileSync, writeFileSync, readdirSync, statSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const registerPath = join(root, 'sources', 'register.json');
const UA = 'Mozilla/5.0 (compatible; TheographiaSourceCheck/1.0; mailto:theographia@example.org)';
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const norm = (s) =>
	String(s ?? '')
		.normalize('NFKD')
		.replace(/[̀-ͯ]/g, '')
		.toLowerCase()
		.replace(/[^a-z0-9]+/g, '');

async function fetchRetry(url, opts = {}, tries = 3) {
	let last;
	for (let i = 0; i < tries; i++) {
		try {
			const res = await fetch(url, {
				redirect: 'follow',
				signal: AbortSignal.timeout(30000),
				...opts,
				headers: { 'user-agent': UA, ...(opts.headers ?? {}) },
			});
			if (res.status === 429 || res.status >= 500) {
				last = new Error('HTTP ' + res.status);
				await sleep(2000 * (i + 1));
				continue;
			}
			return res;
		} catch (e) {
			last = e;
			await sleep(1500 * (i + 1));
		}
	}
	throw last;
}

async function checkBook(e) {
	const url = `https://openlibrary.org/api/books?bibkeys=ISBN:${e.isbn}&format=json&jscmd=data`;
	const res = await fetchRetry(url);
	const rec = (await res.json())['ISBN:' + e.isbn];
	if (!rec) return 'ISBN not found in Open Library';
	const catalogTitle = norm(rec.title + ' ' + (rec.subtitle ?? ''));
	const mine = norm(e.title.split(':')[0].replace(/,\s*vol\..*$/i, ''));
	const mineFull = norm(e.title);
	const titleOk = catalogTitle.includes(mine) || mineFull.includes(norm(rec.title));
	const pubMine = norm(e.publisher);
	const pubOk = (rec.publishers ?? []).some((p) => {
		const q = norm(p.name);
		return q.includes(pubMine) || pubMine.includes(q);
	});
	const yearOk = String(rec.publish_date ?? '').includes(e.year);
	const problems = [];
	if (!titleOk) problems.push(`title differs (catalog: "${rec.title}")`);
	if (!pubOk) problems.push(`publisher differs (catalog: ${(rec.publishers ?? []).map((p) => p.name).join(', ')})`);
	if (!yearOk) problems.push(`year differs (catalog: ${rec.publish_date})`);
	return problems.length ? problems.join('; ') : null;
}

async function checkOnline(e) {
	if (e.skipUrlCheck) return null;
	const res = await fetchRetry(e.url);
	if (!res.ok) return 'HTTP ' + res.status;
	if (e.expect) {
		const text = await res.text();
		if (!text.toLowerCase().includes(e.expect.toLowerCase())) return `page does not contain "${e.expect}"`;
	}
	return null;
}

async function checkRegister() {
	const entries = JSON.parse(readFileSync(registerPath, 'utf8'));
	const ids = new Set();
	let failed = 0;
	for (const e of entries) {
		let problem = null;
		if (ids.has(e.id)) problem = 'duplicate id';
		ids.add(e.id);
		try {
			if (!problem) problem = e.kind === 'book' ? await checkBook(e) : await checkOnline(e);
		} catch (err) {
			problem = 'could not check: ' + err.message;
		}
		console.log(`${problem ? 'FAIL' : 'ok  '}  ${e.id}${problem ? '  ' + problem : ''}`);
		if (problem) failed++;
		await sleep(400);
	}
	console.log(`\n${entries.length - failed} of ${entries.length} entries passed.`);
	return failed;
}

function walk(dir) {
	const out = [];
	for (const name of readdirSync(dir)) {
		const p = join(dir, name);
		if (statSync(p).isDirectory()) out.push(...walk(p));
		else if (/\.(md|mdx)$/.test(name)) out.push(p);
	}
	return out;
}

async function checkArticles() {
	const urls = new Map();
	for (const file of walk(join(root, 'src', 'content', 'docs'))) {
		const text = readFileSync(file, 'utf8');
		for (const m of text.matchAll(/https?:\/\/[^\s)>\]"'`]+/g)) {
			const u = m[0].replace(/[.,;:]+$/, '');
			if (!urls.has(u)) urls.set(u, []);
			urls.get(u).push(file.replace(root + '/', ''));
		}
	}
	let failed = 0;
	for (const [u, files] of urls) {
		let problem = null;
		try {
			const res = await fetchRetry(u);
			if (!res.ok) problem = 'HTTP ' + res.status;
		} catch (err) {
			problem = 'could not check: ' + err.message;
		}
		console.log(`${problem ? 'FAIL' : 'ok  '}  ${u}${problem ? '  ' + problem + '  (' + files.join(', ') + ')' : ''}`);
		if (problem) failed++;
		await sleep(300);
	}
	console.log(`\n${urls.size - failed} of ${urls.size} links passed.`);
	return failed;
}

function writeTable() {
	const entries = JSON.parse(readFileSync(registerPath, 'utf8'));
	const books = entries.filter((e) => e.kind === 'book');
	const online = entries.filter((e) => e.kind !== 'book');
	const cell = (s) => String(s ?? '').replace(/\|/g, '/');
	let md = `# Verified source register

This is the list of works Theographia articles may cite. Each entry was checked once, and the check can be repeated at any time with \`node scripts/check-citations.mjs\`. The machine-readable source of truth is \`register.json\`; this page is generated from it with \`node scripts/check-citations.mjs --table\`.

## What "verified" means here

- **Books:** the ISBN exists in the Open Library catalog and its title, publisher and year match this register. That shows the book is real and correctly described. It does **not** show what is on any page.
- **Online texts:** the page loads and contains the expected text. It does not show that the page supports a particular claim.
- **Page and chapter numbers are never recorded here.** Cite a chapter or page in an article only when the text has been read.
- The "Notes" column lists anything the catalog record could not confirm, such as an edition. Confirm those from the title page before citing.

## How to add a work

1. Add an entry to \`register.json\` with the fields shown by the existing entries (use an ISBN for books, a URL and an \`expect\` phrase for online texts).
2. Run \`node scripts/check-citations.mjs\`. Fix the entry until it passes. A failure usually means the ISBN, publisher or year was wrong.
3. Run \`node scripts/check-citations.mjs --table\` to regenerate this page.

## Not yet verified (do not cite until added above)

McGrath, *Christian Theology: An Introduction*, 6th ed. (Wiley-Blackwell, 2016); remaining volumes of Pelikan, *The Christian Tradition*; remaining volumes of *The Cambridge History of Christianity*; the *New Oxford Annotated Bible*; Barth, *Church Dogmatics*; Grudem, *Systematic Theology*.

## Books

| ID | Author or editor | Title | Publisher | Year | ISBN | Notes |
|---|---|---|---|---|---|---|
`;
	for (const e of books) {
		md += `| ${cell(e.id)} | ${cell(e.who)} | *${cell(e.title)}*${e.edition ? ', ' + cell(e.edition) : ''} | ${cell(e.publisher)} | ${cell(e.year)} | ${cell(e.isbn)} | ${cell(e.note)} |\n`;
	}
	md += `\n## Online texts and documents\n\n| ID | Author | Title | Link | Notes |\n|---|---|---|---|---|\n`;
	for (const e of online) {
		md += `| ${cell(e.id)} | ${cell(e.who)} | ${cell(e.title)} | ${e.url} | ${cell(e.note)} |\n`;
	}
	writeFileSync(join(root, 'sources', 'README.md'), md);
	console.log('Wrote sources/README.md');
}

const arg = process.argv[2];
if (arg === '--table') {
	writeTable();
} else {
	const failed = arg === '--articles' ? await checkArticles() : await checkRegister();
	process.exit(failed ? 1 : 0);
}
