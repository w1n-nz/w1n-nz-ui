<script lang="ts">
	import { onMount } from 'svelte';

	type Props = {
		/** Force the banner on or off. Leave it unset to show it only on <name>.dev.w1n.nz. */
		enabled?: boolean;
	};

	let { enabled }: Props = $props();

	const DEV_SUFFIX = '.dev.w1n.nz';

	// Read in the browser, so the same build works wherever it is served.
	let host = $state('');
	onMount(() => {
		host = location.hostname;
	});

	// <name>.dev.w1n.nz -> https://<name>.w1n.nz
	let prod = $derived(
		host.endsWith(DEV_SUFFIX) ? `https://${host.slice(0, -DEV_SUFFIX.length)}.w1n.nz` : ''
	);
	let show = $derived(enabled ?? prod !== '');

	// Page-sized components subtract the banner's height so a centred page doesn't scroll.
	$effect(() => {
		if (!show) return;
		document.documentElement.style.setProperty('--dev-banner-h', '2.25rem');
		return () => document.documentElement.style.removeProperty('--dev-banner-h');
	});
</script>

{#if show}
	<div
		class="sticky top-0 z-50 flex h-9 items-center justify-center gap-3 bg-ink px-4 text-sm text-surface"
		role="status"
	>
		<span>Work in progress: this is the dev version of the site.</span>
		{#if prod}
			<a class="underline underline-offset-2" href={prod}>Open the live site</a>
		{/if}
	</div>
{/if}
