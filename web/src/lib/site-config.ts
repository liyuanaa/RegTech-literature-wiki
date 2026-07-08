/**
 * Domain-agnostic site identity. Every user-facing brand string flows from
 * here, driven by `NEXT_PUBLIC_*` env vars (build-time) with generic defaults so
 * the template runs out of the box. Override these in `.env.local` (see
 * `.env.example`) to brand the wiki for your own research domain.
 */
export const siteConfig = {
  title: process.env.NEXT_PUBLIC_SITE_TITLE ?? "Literature Wiki",
  description:
    process.env.NEXT_PUBLIC_SITE_DESCRIPTION ??
    "Browse, search, and chat with a research-literature wiki.",
  greeting:
    process.env.NEXT_PUBLIC_SITE_GREETING ?? "How can I help you today?",
  composerPlaceholder:
    process.env.NEXT_PUBLIC_SITE_PLACEHOLDER ?? "Ask the literature wiki…",
  // Chat needs a live backend (the agentic-search API). A static GitHub Pages
  // build has no backend, so the deploy workflow sets NEXT_PUBLIC_ENABLE_CHAT=false
  // to hide the Chat surface (nav link + home redirect). Defaults to enabled, so
  // local dev / Vercel / any backed deployment keep Chat unchanged.
  chatEnabled: process.env.NEXT_PUBLIC_ENABLE_CHAT !== "false",
};
