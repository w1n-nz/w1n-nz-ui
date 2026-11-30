<script lang="ts">
	import { onMount } from 'svelte';
	import Card from './Card.svelte';

	type Props = {
		/** Where the link out of the page points. */
		home?: string;
	};

	let { home = '/' }: Props = $props();

	// Read in the browser: the same prerendered file is served for every missing address on a site.
	let path = $state('');
	onMount(() => {
		path = location.pathname;
	});
</script>

<svelte:head>
	<title>Page not found</title>
	<meta name="robots" content="noindex" />
</svelte:head>

<main
	class="grid min-h-[calc(100dvh-var(--dev-banner-h,0px))] place-items-center bg-line/40 p-6"
>
	<div class="w-full max-w-sm">
		<h1 class="mb-3 text-center font-mono text-sm text-muted">404</h1>
		<Card title="Page not found">
			<p class="mt-2 text-muted">
				{#if path}
					<span class="font-mono break-all">{path}</span> doesn't exist here.
				{:else}
					There's nothing at this address.
				{/if}
			</p>
			<p class="mt-4"><a class="text-brand hover:underline" href={home}>Go to the home page</a></p>
		</Card>
	</div>
</main>
