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

## Site pages

Besides `Card`, the package has the pages and chrome every `*.w1n.nz` site shares:

| Component | What it is |
| --- | --- |
| `ComingSoon` | The "coming soon" page a new site starts with. Reads the hostname in the browser. |
| `NotFound` | A 404 page. Render it at a prerendered `/404` route, or from `+error.svelte` when `page.status` is 404. |
| `DevBanner` | A "work in progress" strip with a link to the live site. It shows itself only on `<name>.dev.w1n.nz`; pass `enabled` to force it on or off. Put it at the top of the root layout. |

`ComingSoon` and `NotFound` size themselves to the viewport minus the banner, so a centred page doesn't scroll on dev.

A site's own `404.html` (whatever it publishes at its root) is served by the server for missing pages; sites without one get
the shared page. For a SvelteKit site, prerender a `/404` route and set `paths: { relative: false }` in the Kit config: the
same file is served at any depth, so its asset links must start with `/`.

## Installing with npm 12

npm 12 refuses `github:` dependencies unless the project opts in. Put this in the project's `.npmrc`:

```
allow-git=root
```
