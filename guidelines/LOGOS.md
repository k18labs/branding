# Logo construction and use

## Authoritative product symbols

The SVGs at `products/<project>/icon.svg` are the product symbol masters from the supplied artwork, except **atomik**, which is a corrected revision. Do not substitute decorative variations for these masters. `k18-arm` deliberately inherits the `k18` symbol pending a separate approved design.

### atomik geometry revision

The supplied atomik drawing used a horizontally elongated outer hexagon and an elliptical green center. The corrected symbol uses a vertically balanced hexagonal perimeter, two mirrored atomic orbits rotated at equal positive/negative 45° angles, and a true circular green center. It has a square `210 × 210` viewBox and `preserveAspectRatio="xMidYMid meet"`. This prevents unintended nonuniform scaling when embedded with correct CSS.

### Safe embedding

```css
.brand-icon { width: 4rem; height: 4rem; object-fit: contain; }
```

Do not combine fixed width and height with `object-fit: fill` or CSS transforms that distort the image. The source icons use #EDEDED strokes and are designed primarily for dark backgrounds. For light surfaces, place icons on a dark neutral container or create formally reviewed alternate artwork.

## Spacing

- Maintain clear space of at least 12.5% of the symbol width on all four sides.
- Avoid cropping, skewing, stretching, filters and drop shadows that compromise legibility.
- Never place detailed technical illustrations behind icons at small sizes.
- Keep the brand symbol proportions unchanged across SVG, PNG and print exports.

## Organization mark

The `organization/wordmark-on-light.svg` and `organization/wordmark-on-dark.svg` assets pair the organization icon with the canonical K18Labs name. They use Inter with Arial/Helvetica/sans-serif fallbacks and are **provisional derived assets**, not a claim of a previously approved K18Labs corporate mark. Review and approve them before formal rollout. The icon masters remain `organization/logo.svg` and `organization/logo-on-dark.svg`; original product symbols are preserved separately.
