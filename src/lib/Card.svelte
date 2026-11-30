<script lang="ts">
	import type { Snippet } from 'svelte';

	type Props = {
		title: string;
		/** Use an absolute URL: this card is rendered on more than one site. */
		href?: string;
		children?: Snippet;
	};

	let { title, href, children }: Props = $props();
</script>

<article class="rounded-card border border-line bg-surface p-5 text-ink">
	<h3 class="text-lg font-semibold">
		{#if href}
			<a class="text-brand hover:underline" {href}>{title}</a>
		{:else}
			{title}
		{/if}
	</h3>
	{@render children?.()}
</article>
