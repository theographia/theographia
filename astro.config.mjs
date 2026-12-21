// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

export default defineConfig({
	site: 'https://theographia.pages.dev',
	integrations: [
		starlight({
			title: 'Theographia',
			// Starlight's built-in Pagefind search (also the default); stated explicitly so it is not lost in a future edit.
			pagefind: true,
			description: 'A Scholarly Christian Encyclopedia',
			customCss: ['./src/styles/theographia.css'],
			components: {
				MarkdownContent: './src/components/MarkdownContent.astro',
				Sidebar: './src/components/Sidebar.astro',
				PageSidebar: './src/components/PageSidebar.astro',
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
				{ tag: 'link', attrs: { rel: 'manifest', href: '/manifest.webmanifest' } },
				{ tag: 'link', attrs: { rel: 'apple-touch-icon', href: '/apple-touch-icon.png' } },
				{ tag: 'meta', attrs: { name: 'theme-color', content: '#0f1b16' } },
			// Social-share image (Starlight already emits og:title/description/url from frontmatter and `site`).
			{ tag: 'meta', attrs: { property: 'og:image', content: 'https://theographia.pages.dev/icon-512.png' } },
			{ tag: 'meta', attrs: { name: 'twitter:card', content: 'summary' } },
			{ tag: 'meta', attrs: { name: 'twitter:image', content: 'https://theographia.pages.dev/icon-512.png' } },
				{
					tag: 'script',
					content:
						"if('serviceWorker' in navigator){window.addEventListener('load',function(){navigator.serviceWorker.register('/sw.js').catch(function(){})})}",
				},
				{
					// Open in the dark theme unless the reader has chosen one.
					tag: 'script',
					content:
						"try{if(localStorage.getItem('starlight-theme')===null)localStorage.setItem('starlight-theme','dark')}catch(e){}",
				},
			],
			sidebar: [
				{
					label: 'Navigation',
					items: [
						{ label: 'Main page', link: '/' },
						{ label: 'All articles', link: '/all-articles/' },
						{ label: 'Glossary', link: '/glossary/' },
					{ label: 'Timeline', link: '/timeline/' },
						{ label: 'Random article', link: '/random/' },
						{ label: 'How we work', link: '/how-we-work/' },
					],
				},
				{
					label: 'Divisions',
					items: [
						{ label: 'Biblical Studies', link: '/biblical-studies/' },
						{ label: 'Systematic Theology', link: '/systematic-theology/' },
						{ label: 'Church History', link: '/church-history/' },
						{ label: 'Historical Figures & Councils', link: '/historical-figures-and-councils/' },
						{ label: 'Apologetics & Philosophy', link: '/apologetics-and-philosophy/' },
						{ label: 'Denominations & Traditions', link: '/denominations-and-traditions/' },
					],
				},
			],
		}),
	],
});
