// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

export default defineConfig({
	integrations: [
		starlight({
			title: 'Theographia',
			description: 'A Scholarly Christian Encyclopedia',
			sidebar: [
				{
					label: 'Biblical Studies',
					items: [{ autogenerate: { directory: 'biblical-studies' } }],
				},
				{
					label: 'Systematic Theology',
					items: [{ autogenerate: { directory: 'systematic-theology' } }],
				},
				{
					label: 'Church History',
					items: [{ autogenerate: { directory: 'church-history' } }],
				},
				{
					label: 'Historical Figures & Councils',
					items: [{ autogenerate: { directory: 'historical-figures-and-councils' } }],
				},
				{
					label: 'Apologetics & Philosophy',
					items: [{ autogenerate: { directory: 'apologetics-and-philosophy' } }],
				},
			],
		}),
	],
});
