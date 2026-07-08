import type { NextConfig } from "next";
import path from "node:path";

// --- GitHub Pages static-export switch --------------------------------------
// A GitHub Pages build sets STATIC_EXPORT=true (see .github/workflows/deploy.yml).
// That flips Next.js into full static export (`output: "export"` → an `out/`
// directory of plain HTML/CSS/JS that GitHub Pages can serve with no Node server).
//
// For a PROJECT repo the site lives under https://<user>.github.io/<repo>/, so
// every asset/link must be prefixed with `/<repo>`. That prefix comes from
// NEXT_PUBLIC_BASE_PATH (the workflow sets it to the repo name). For a USER repo
// (<user>.github.io) leave it empty. Local dev and Vercel builds set neither var,
// so they keep the normal server behaviour and Chat keeps working unchanged.
const isStaticExport = process.env.STATIC_EXPORT === "true";
const basePath = process.env.NEXT_PUBLIC_BASE_PATH ?? "";

const nextConfig: NextConfig = {
  // Pin the file-tracing root to this web project so Next.js does not infer a
  // different workspace root (which emits a warning) when the repo sits inside
  // a larger monorepo or alongside other lockfiles.
  outputFileTracingRoot: path.join(__dirname),

  ...(isStaticExport
    ? {
        output: "export",
        // Static hosts serve /path/ as /path/index.html — trailingSlash makes the
        // emitted files and internal links agree so deep links don't 404.
        trailingSlash: true,
        // GitHub Pages has no Next.js image optimizer; serve images unoptimised.
        images: { unoptimized: true },
        // Serve under /<repo> on project pages; empty for a user page.
        ...(basePath ? { basePath, assetPrefix: basePath } : {}),
      }
    : {}),
};

export default nextConfig;
