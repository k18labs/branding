# K18Labs Branding

The single source of truth for **K18Labs** visual assets, product artwork, design tokens, and brand guidelines.

This repository contains the **six user-supplied master product icons**, the corrected atomik master, a k18-arm alias, and derived banners/wordmarks. The repository's existing Apache-2.0 LICENSE has been preserved.

## Products

| Product | Purpose | Accent | Assets |
|---|---|---|---|
| **k18** | Operating system engineering | `#FB923C` | [icon](products/k18/icon.svg) · [banner](products/k18/banner.svg) · [wordmark](products/k18/wordmark.svg) |
| **k18-arm** | ARM architecture support for k18 | `#FB923C` | [icon](products/k18-arm/icon.svg) · [banner](products/k18-arm/banner.svg) · [wordmark](products/k18-arm/wordmark.svg) |
| **relay** | Secure connectivity infrastructure | `#2DD4BF` | [icon](products/relay/icon.svg) · [banner](products/relay/banner.svg) · [wordmark](products/relay/wordmark.svg) |
| **seal** | Security and trust infrastructure | `#A78BFA` | [icon](products/seal/icon.svg) · [banner](products/seal/banner.svg) · [wordmark](products/seal/wordmark.svg) |
| **vNET** | Software-defined virtual networking | `#3B82F6` | [icon](products/vNET/icon.svg) · [banner](products/vNET/banner.svg) · [wordmark](products/vNET/wordmark.svg) |
| **memguard** | Native memory protection and diagnostics | `#F87171` | [icon](products/memguard/icon.svg) · [banner](products/memguard/banner.svg) · [wordmark](products/memguard/wordmark.svg) |
| **atomik** | Distributed workload orchestration | `#4ADE80` | [icon](products/atomik/icon.svg) · [banner](products/atomik/banner.svg) · [wordmark](products/atomik/wordmark.svg) |
| **nucleus** | Self-hosted backend infrastructure | `#EAB308` | [icon](products/nucleus/icon.svg) · [banner](products/nucleus/banner.svg) · [wordmark](products/nucleus/wordmark.svg) |

## Organization identity

- Organization identity: [icon for light backgrounds](organization/logo.svg), [icon for dark backgrounds](organization/logo-on-dark.svg), [wordmark lockup for light backgrounds](organization/wordmark-on-light.svg), [wordmark lockup for dark backgrounds](organization/wordmark-on-dark.svg), [banner](organization/banner.svg), and [favicon](organization/favicon.svg). The wordmarks pair the organization icon with the canonical K18Labs name.
- [Brand foundation](BRAND.md), [colors](guidelines/COLORS.md), [typography](guidelines/TYPOGRAPHY.md), [logo usage](guidelines/LOGOS.md), [web integration](guidelines/WEB.md) and [naming](guidelines/NAMING.md).
- [Machine-readable tokens](tokens/colors.json) and [CSS variables](tokens/tokens.css).
- [GitHub](templates/github/), [social](templates/social/) and [presentation](templates/presentations/) templates.

## atomik geometry fix

The uploaded atomik source looked horizontally stretched. The updated SVG now uses a balanced geometric hexagon, mirrored ±45° orbital paths and a **circular** nucleus instead of an oval. It retains the original `#4ADE80` nucleus and `#EDEDED` outlines. All SVGs are resolution independent; avoid CSS that forces a distorted aspect ratio.

## Consuming assets

For production websites or apps, **vendor or pin a release tag / commit SHA**. Do not depend on `main` URLs at runtime. Preserve `viewBox` and use `object-fit: contain`. Master product symbols are optimized for dark neutral backgrounds.

## Validation

```sh
python3 scripts/validate_assets.py
```

The CI workflow runs the same asset validation on every push and pull request.

## Rights and brand use

See [LICENSE](LICENSE) (Apache-2.0) and [TRADEMARKS.md](TRADEMARKS.md). Copyright licensing is not blanket trademark authorization. The organization wordmark and icon variants generated for this initial repository need brand-owner review before being declared final. No font files are distributed.

## Contribution workflow

Propose changes with an SVG source, rendered previews on light and dark backgrounds, rationale, and any related token or documentation updates. Keep original product artwork unchanged unless a revision is explicitly approved.
