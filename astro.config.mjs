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
				{
					// Open in the dark theme unless the reader has chosen one.
					tag: 'script',
					content:
						"try{if(localStorage.getItem('starlight-theme')===null)localStorage.setItem('starlight-theme','dark')}catch(e){}",
				},
				{
					// Apply the reader's saved Appearance choices before the page paints.
					tag: 'script',
					content:
						"try{var d=document.documentElement,t=localStorage.getItem('theo-text'),w=localStorage.getItem('theo-width');if(t)d.dataset.theoText=t;if(w)d.dataset.theoWidth=w}catch(e){}",
				},
			],
			sidebar: [
				{
					label: 'Navigation',
					items: [
						{ label: 'Main page', link: '/' },
						{ label: 'All articles', link: '/all-articles/' },
						{ label: 'Random article', link: '/random/' },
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
				{
					label: 'Categories',
					items: [
						{ label: 'Biblical Studies', link: '/category/biblical-studies/' },
						{ label: 'Theology & Doctrine', link: '/category/theology-and-doctrine/' },
						{ label: 'Church History', link: '/category/church-history/' },
						{ label: 'Key Figures', link: '/category/key-figures/' },
						{ label: 'Denominations & Traditions', link: '/category/denominations-and-traditions/' },
					],
				},
			],
		}),
	],
});
