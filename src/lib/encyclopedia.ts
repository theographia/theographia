// Shared helpers: the article index (sources/article-index.csv) and the list of published pages.
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { getCollection } from 'astro:content';

export const DIVISIONS = [
	{ slug: 'biblical-studies', label: 'Biblical Studies' },
	{ slug: 'systematic-theology', label: 'Systematic Theology' },
	{ slug: 'church-history', label: 'Church History' },
	{ slug: 'historical-figures-and-councils', label: 'Historical Figures & Councils' },
	{ slug: 'apologetics-and-philosophy', label: 'Apologetics & Philosophy' },
	{ slug: 'denominations-and-traditions', label: 'Denominations & Traditions' },
];

export type IndexRow = {
	title: string;
	id: string;
	category: string;
	subcategory: string;
	priority: string;
	prerequisites: string[];
	related: string[];
};

function parseCsv(text: string): string[][] {
	const rows: string[][] = [];
	let row: string[] = [];
	let field = '';
	let quoted = false;
	for (let i = 0; i < text.length; i++) {
		const c = text[i];
		if (quoted) {
			if (c === '"' && text[i + 1] === '"') {
				field += '"';
				i++;
			} else if (c === '"') quoted = false;
			else field += c;
		} else if (c === '"') quoted = true;
		else if (c === ',') {
			row.push(field);
			field = '';
		} else if (c === '\n' || c === '\r') {
			if (c === '\r' && text[i + 1] === '\n') i++;
			row.push(field);
			field = '';
			if (row.length > 1 || row[0] !== '') rows.push(row);
			row = [];
		} else field += c;
	}
	if (field !== '' || row.length) {
		row.push(field);
		rows.push(row);
	}
	return rows;
}

const splitList = (s: string) =>
	s
		.split('|')
		.map((x) => x.trim())
		.filter(Boolean);

let cache: IndexRow[] | null = null;
export function loadIndex(): IndexRow[] {
	if (cache) return cache;
	const text = readFileSync(join(process.cwd(), 'sources', 'article-index.csv'), 'utf-8').replace(/^\uFEFF/, '');
	const [head, ...body] = parseCsv(text);
	const col = (name: string) => head.indexOf(name);
	cache = body.map((r) => ({
		title: r[col('Title')],
		id: r[col('Article ID')],
		category: r[col('Category')],
		subcategory: r[col('Subcategory')].replace(/^\d+\.\s*/, ''),
		priority: r[col('Priority')].replace(/^P\d\s*[—-]\s*/, ''),
		prerequisites: splitList(r[col('Prerequisite Articles')]),
		related: splitList(r[col('Related Articles')]),
	}));
	return cache;
}

export const slugify = (s: string) =>
	s
		.toLowerCase()
		.replace(/&/g, ' and ')
		.replace(/[^a-z0-9]+/g, '-')
		.replace(/^-+|-+$/g, '');

export type Published = { title: string; description: string; url: string; division: string };

const isIndexId = (id: string) => id === 'index' || id.endsWith('/index') || DIVISIONS.some((d) => d.slug === id);

export async function getPublished(): Promise<Published[]> {
	const docs = await getCollection('docs');
	return docs
		.filter((e) => !isIndexId(e.id) && e.id.includes('/'))
		.map((e) => ({
			title: e.data.title,
			description: e.data.description ?? '',
			url: `/${e.id}/`,
			division: e.id.split('/')[0],
		}))
		.sort((a, b) => a.title.localeCompare(b.title));
}

export const isDivisionIndex = (id: string) => DIVISIONS.some((d) => d.slug === id || `${d.slug}/index` === id);

export type ArticleImage = { file: string; caption: string; credit: string; license: string; source: string };

export function loadImages(): Record<string, ArticleImage> {
	try {
		return JSON.parse(readFileSync(join(process.cwd(), 'src', 'data', 'article-images.json'), 'utf-8'));
	} catch {
		return {};
	}
}

// Everything the article chrome needs for one docs entry, or null when the page is not an article.
export async function articleContext(entry: { id: string; data: { title: string } } | undefined) {
	const id = entry?.id ?? '';
	if (!entry || !id.includes('/') || isDivisionIndex(id)) return null;
	const row = loadIndex().find((r) => r.title === entry.data.title);
	if (!row) return null;
	const published = await getPublished();
	return {
		row,
		division: id.split('/')[0],
		publishedMap: new Map(published.map((p) => [p.title, p.url])),
		image: loadImages()[row.id] ?? null,
	};
}
