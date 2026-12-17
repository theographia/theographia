// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

export default defineConfig({
	integrations: [
		starlight({
			title: 'Theographia',
			description: 'A Scholarly Christian Encyclopedia',
			customCss: ['./src/styles/theographia.css'],
			components: {
				MarkdownContent: './src/components/MarkdownContent.astro',
				PageTitle: './src/components/PageTitle.astro',
				Footer: './src/components/Footer.astro',
			},
			head: [
				{ tag: 'link', attrs: { rel: 'preconnect', href: 'https://fonts.googleapis.com' } },
				{ tag: 'link', attrs: { rel: 'preconnect', href: 'https://fonts.gstatic.com', crossorigin: '' } },
				{
					tag: 'link',
					attrs: {
						rel: 'stylesheet',
						href: 'https://fonts.googleapis.com/css2?family=Cinzel:wght@500;600&family=EB+Garamond:ital,wght@0,400;0,500;0,600;1,400&display=swap',
					},
				},
				{
					// Open in the dark theme unless the reader has chosen one.
					tag: 'script',
					content:
						"try{if(!localStorage.getItem('starlight-theme'))localStorage.setItem('starlight-theme','dark')}catch(e){}",
				},
			],
			sidebar: [
				{ label: 'All articles', link: '/all-articles/' },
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
				{
					label: 'Denominations & Traditions',
					items: [{ autogenerate: { directory: 'denominations-and-traditions' } }],
				},
			],
		}),
	],
});
