# Website implementation guidance

The visual direction combines **enterprise-grade product organization** with **restrained, premium product presentation**. These are design goals, not permissions to copy another company's interface.

- Mixed dark/light layout: dark hero, light editorial technology directory and deliberately chosen alternating sections.
- Navigation categories: Products, Developers, Company.
- Show k18 and k18-arm separately in the product directory, with correct inheritance of the k18 icon.
- Keep product capability descriptions and release status grounded in actual project documentation.
- Avoid generic SaaS card walls, stock diagrams, invented customer logos or unsupported enterprise assertions.
- Use SVG assets through version-pinned repository files or vendored copies, not external runtime hotlinks.
- UI controls must be keyboard accessible, with focus states and reduced-motion support.
- Preserve the SVG aspect ratio using CSS `object-fit: contain` or an `img` without forced distortion.

See `tokens/` for the initial website color and typography contracts.
