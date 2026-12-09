# Color standards

The K18Labs organization uses a neutral black/white foundation; products have their own accents. Treat this as a **design-token baseline**, not as proof that all contexts meet accessibility contrast requirements.

| Token | Value | Purpose |
|---|---|---|
| Dark canvas | `#09090B` | Main dark surface |
| Dark surface | `#111116` | Secondary dark surface |
| Light canvas | `#FAFAFA` | Light editorial sections |
| Dark-theme text | `#F4F4F5` | Text on dark |
| Light-theme text | `#151518` | Text on light |
| Muted text | `#A5A5B0` | Secondary metadata on appropriate backgrounds |
| Dark divider | `#27272C` | Borders |

## Products

- **k18:** `#FB923C`
- **k18-arm:** `#FB923C`
- **relay:** `#2DD4BF`
- **seal:** `#A78BFA`
- **vNET:** `#3B82F6`
- **memguard:** `#F87171`
- **atomik:** `#4ADE80`
- **nucleus:** `#EAB308`

## Rules

- Organization layouts remain neutral; product colors identify products, not page themes.
- Never rely on color alone to convey product identity or status.
- Check contrast for each foreground/background pairing against WCAG 2.2 AA. Product accents are not automatically accessible text colors.
- Use exact HEX values for master assets. Create additional accessible UI shades only in consuming applications and document them.
- Do not adjust source SVG color values casually.
