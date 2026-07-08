/**
 * The build-time base path the site is served under.
 *
 * On a GitHub Pages PROJECT site the app lives at
 * `https://<user>.github.io/<repo>/`, so client-side `fetch()` calls to
 * public/ assets (e.g. `/wiki-index.json`) must be prefixed with `/<repo>` or
 * they 404. Next `<Link>`/`<Image>` already prepend `basePath` automatically,
 * but a raw `fetch` of a static asset does not — hence this helper.
 *
 * The value comes from `NEXT_PUBLIC_BASE_PATH` (set by the deploy workflow) and
 * is inlined at build time. Empty for local dev, Vercel, and user pages.
 */
export const BASE_PATH = process.env.NEXT_PUBLIC_BASE_PATH ?? "";

/** Prefix an absolute public-asset path with the build-time base path. */
export function withBasePath(path: string): string {
  const clean = path.startsWith("/") ? path : `/${path}`;
  return `${BASE_PATH}${clean}`;
}
