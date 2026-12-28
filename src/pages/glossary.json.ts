// Glossary data for the hover definitions and Key terms boxes (read in the browser).
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { getPublished } from '../lib/encyclopedia';

export async function GET() {
	const terms: { term: string; definition: string; article?: string; varies?: boolean; hover?: boolean; match?: string[]; skip?: string[]; cs?: boolean }[] = JSON.parse(
		readFileSync(join(process.cwd(), 'src', 'data', 'glossary.json'), 'utf-8'),
	);
	const published = await getPublished();
	const urlOf = (title?: string) => (title ? published.find((p) => p.title === title)?.url : undefined);
	const out = terms
		.filter((t) => t.hover !== false)
		.map((t) => ({
			term: t.term,
			// The label is left out when the definition already says that views differ.
			def: t.definition + (t.varies && !/differ|disagree|divided/i.test(t.definition) ? ' Traditions differ.' : ''),
			anchor: t.term.toLowerCase().replace(/[^a-z0-9]+/g, '-'),
			article: t.article ?? null,
			url: urlOf(t.article) ?? null,
			match: t.match ?? null,
			skip: t.skip ?? null,
			cs: t.cs ?? false,
		}));
	return new Response(JSON.stringify(out), { headers: { 'Content-Type': 'application/json' } });
}
