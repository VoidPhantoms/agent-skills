# VoidPhantoms visual system

This guide records the visual rules used by the profile and Agent Skills Library READMEs.

## Identity

- **Canvas:** white to cool blue-white (#FFFFFF, #F2F8FD).
- **Primary ink:** deep Atlantic navy (#153B60).
- **Action blue:** clear technical blue (#287DB7).
- **Signal accent:** ice cyan (#56C2D3).
- **Structure:** pale blue-grey (#D9E7F1).
- **Typography:** Arial / Helvetica SVG fallbacks for broad rendering compatibility; GitHub Markdown typography remains native.

## Composition

The profile and library banners share a geometric network core, orbit paths and a quiet technical grid. Their copy differs by purpose:

- Profile: **Engineering, with intent.**
- Library: **Agentic Skills Library.**

The profile banner introduces the identity. The library banner explains the collection and its verified scale.

## Motion language

Motion is deliberately ambient rather than attention-seeking:

- orbital points travel slowly along a closed path;
- the core breathes gently;
- signal paths move with a slow dash offset;
- no flashing, rapid strobing, sound, JavaScript, external runtime or user tracking.

Each SVG contains its still artwork as the underlying state, so the design remains legible when animation is not played.

## GitHub compatibility

GitHub README rendering is not a browser application: it does not run arbitrary JavaScript or page CSS. SVG animation support may vary by client, proxy, or security policy. The artwork therefore does not depend on motion to communicate its message. The static SVG banner already in assets/voidphantoms-agentic-banner.svg remains available as a conservative fallback.

## Maintenance

- Keep the profile and library banners on the same visual tokens.
- Do not add fabricated repository statistics or unverified activity claims.
- Update collection counts only after reconciling SKILL_INDEX.md, SOURCES.md and the upstream register.
- Preserve the separate meaning of direct skill folders and pinned upstream repositories.
- Keep external logos and publisher names linked to their source organizations.
