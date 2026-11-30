# w1n-nz-ui
A repo containing my consistant ui components

Used by other repos as `@w1n-nz/ui`, installed from a git tag:

```sh
npm install github:w1n-nz/w1n-nz-ui#v0.1.0
```

```css
@import 'tailwindcss';
@import '@w1n-nz/ui/theme.css';
```

```svelte
<script lang="ts">
	import { Card } from '@w1n-nz/ui';
</script>
```

It ships source, so don't add `build`, `prepare` or install scripts to `package.json`.
