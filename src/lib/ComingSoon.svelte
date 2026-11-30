<script lang="ts">
	import { onMount } from 'svelte';
	import Card from './Card.svelte';

	type Props = {
		/** Shown above the card. Defaults to the address in the browser's location bar. */
		host?: string;
	};

	let { host }: Props = $props();

	// Read in the browser, so one prerendered build can be copied into any number of sites.
	let seen = $state('');
	onMount(() => {
		seen = location.hostname;
	});
	let shown = $derived(host ?? seen);
</script>

<svelte:head>
	<title>{shown ? `${shown} · coming soon` : 'Coming soon'}</title>
	<meta name="robots" content="noindex" />
</svelte:head>

<main
	class="grid min-h-[calc(100dvh-var(--dev-banner-h,0px))] place-items-center bg-line/40 p-6"
>
	<div class="w-full max-w-sm">
		<h1 class="mb-3 text-center font-mono text-sm text-muted" class:invisible={!shown}>
			{shown || 'w1n.nz'}
		</h1>
		<Card title="Coming soon">
			<p class="mt-2 text-muted">Nothing is published here yet. Check back soon.</p>
		</Card>
	</div>
</main>
