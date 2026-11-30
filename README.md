# w1n-nz-ui

Shared UI for the `*.w1n.nz` sites: Svelte 5 components, theme tokens and a default favicon set.

**Package:** `@w1n-nz/ui` · installed from a git tag, not from npm

## About

One place for the pieces every site shares, so the sites look like they belong together. It ships source
(Svelte and CSS), not a build, so don't add `build`, `prepare` or install scripts to `package.json`: npm would run them
in every project that installs it. Styling is Tailwind CSS v4; the design tokens in `theme.css` are placeholders until
the visual design is decided.

## Install

```sh
npm install github:w1n-nz/w1n-nz-ui#v0.2.0
```

npm 12 refuses `github:` dependencies unless the project opts in, so put this in the project's `.npmrc`:

```
allow-git=root
```

## Usage

```css
@import 'tailwindcss';
@import '@w1n-nz/ui/theme.css';
```

```svelte
<script lang="ts">
	import { Card } from '@w1n-nz/ui';
</script>

<Card title="Hello">Nice.</Card>
```

### Components

| Component | What it is |
| --- | --- |
| `Card` | A bordered card with a title and optional link. |
| `ComingSoon` | The "coming soon" page a new site starts with. Reads the hostname in the browser. |
| `NotFound` | A 404 page. Render it at a prerendered `/404` route, or from `+error.svelte` when `page.status` is 404. |
| `DevBanner` | A "work in progress" strip with a link to the live site. It shows itself only on `<name>.dev.w1n.nz`; pass `enabled` to force it on or off. Put it at the top of the root layout. |

`ComingSoon` and `NotFound` size themselves to the viewport minus the banner, so a centred page doesn't scroll on dev.

A site's own `404.html` (whatever it publishes at its root) is served by the server for missing pages; sites without one get
the shared page. For a SvelteKit site, prerender a `/404` route and set `paths: { relative: false }` in the Kit config: the
same file is served at any depth, so its asset links must start with `/`.

### Favicons

The package carries a default favicon set: `@w1n-nz/ui/favicon.svg`, `@w1n-nz/ui/favicon.ico` and
`@w1n-nz/ui/apple-touch-icon.png`. The server serves these for any site that doesn't publish its own, so a site needs
nothing to get them. To use one explicitly (or to customise), copy the files into the project's `static/` folder, or import
them: `import favicon from '@w1n-nz/ui/favicon.svg'`. `scripts/make-favicons.py` regenerates the `.ico` and the Apple icon
from the SVG's shape (Python standard library only).

## Development

```sh
npm install
npm run check
```

Work on a branch and open a pull request into `main`; `main` only takes pull requests.

## Releases

Consumers install a git tag, so a tag is a release: never move or delete one once a project has installed it.

1. Land the changes on `main` through a pull request. Use [Conventional Commits](https://www.conventionalcommits.org):
   `fix:` bumps the patch version, `feat:` the minor, and `feat!:` (or a `BREAKING CHANGE:` footer) the major. While the
   version is `0.x`, a minor bump is allowed to break things.
2. In that pull request, set `"version"` in `package.json` to the new number.
3. Tag the merge commit and publish a release with generated notes:

   ```sh
   git checkout main && git pull
   git tag -a vX.Y.Z -m "vX.Y.Z"
   git push origin vX.Y.Z
   gh release create vX.Y.Z --generate-notes
   ```

4. Update a project by changing the tag in its `package.json`: `github:w1n-nz/w1n-nz-ui#vX.Y.Z`.

Check that `package.json` says the same version as the tag before tagging. `v0.1.1` was tagged on the same commit as `v0.1.0`
(the `package.json` still said 0.1.0), so treat 0.1.1 as skipped: the next release is `v0.2.0`.

## License

[MIT](LICENSE) © 2026 w1n
