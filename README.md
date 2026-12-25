# cn-food-label

A Codex skill for reviewing Chinese labels on prepackaged food, especially imported extra virgin olive oil. It helps check label text, nutrition, bilingual correspondence, dates, barcode and print handoff, and estimate the package's maximum surface area.

## Install

Download this repository and copy the `cn-food-label` folder into your Codex skills directory. Keep `SKILL.md`, `agents`, `references`, and `scripts` together. Then ask Codex to use the skill for a Chinese food label review.

## Inputs

Provide the product category, destination, production/import dates, original label and Chinese draft, package dimensions, and any evidence needed for claims. For a rectangular package give height, width and depth; for a cylinder give height and circumference or diameter. For an irregular shape provide a measured circumference, net area or dieline rather than assuming a cylinder from outer dimensions.

## Standards and limits

Standard PDFs are not redistributed here. Obtain the authoritative texts from official sources and check the applicable version, effective date and transition rules for each product. `references/rules.md` contains starting points and links; `references/geometry.md` explains the area inputs.

This is a review aid, not a guarantee of compliance. Verify findings against current authoritative requirements and have a qualified person review the final label and print files.

## License

MIT for this repository's original material. External standards and linked sources have their own terms.
