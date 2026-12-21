// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

export default defineConfig({
	integrations: [
		starlight({
			title: 'Theographia',
			description: 'A Scholarly Christian Encyclopedia',
			customCss: ['./src/styles/theographia.css', './src/styles/wikipedia-skin.css'],
			components: {
				MarkdownContent: './src/components/MarkdownContent.astro',
				Sidebar: './src/components/Sidebar.astro',
				PageSidebar: './src/components/PageSidebar.astro',
				PageTitle: './src/components/PageTitle.astro',
				Footer: './src/components/Footer.astro',
			},
			head: [
				{
					// Open in the light theme (Wikipedia look) unless the reader has chosen one since this skin.
					tag: 'script',
					content:
						"try{if(localStorage.getItem('theo-skin')!=='wiki'){localStorage.setItem('theo-skin','wiki');localStorage.setItem('starlight-theme','light')}}catch(e){}",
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
