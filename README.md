# RAZZAQ STUDIOS

Independent creative production archive for original stories, screenplays, films, animation series, cinematic universes, and multimedia projects.

**Repository:** `razzaq-studios`  
**Owner:** razzaqinspires  
**Default branch:** `main`

## Purpose

This repository is the central source-controlled archive for original creative works. Each title is stored in its own project directory, with episode-level production folders and versioned documentation.

## Repository structure

```text
razzaq-studios/
├── stories/
│   ├── palung-waktu/
│   │   ├── README.md
│   │   └── episode-01/
│   │       ├── screenplay/
│   │       ├── characters/
│   │       ├── environments/
│   │       ├── spirits-and-vfx/
│   │       ├── props/
│   │       ├── storyboard/
│   │       ├── audio/
│   │       ├── subtitles/
│   │       ├── animation/
│   │       └── production/
│   └── future-projects/
├── films/
├── short-films/
├── animation-series/
├── shared-assets/
├── templates/
├── documentation/
├── PROJECT_INDEX.json
└── CONTRIBUTING.md
```

## Current catalog

| Project | Type | Status |
|---|---|---|
| [PALUNG WAKTU](stories/palung-waktu/README.md) | Original fantasy short-drama series | In production |

## Project organization

Every project should include:
- A project identity and README.
- Canonical story materials and continuity rules.
- Character, environment, prop, and VFX bibles.
- Episode-specific screenplay and dialogue.
- Storyboard and shot-level animation instructions.
- Audio, subtitle, and edit references.
- Asset manifest, QC report, and versioned release notes.

## Asset integrity

Do not silently replace canonical source files. Preserve supplied originals, record provenance and attribution, and track file hashes for binary deliverables when they are committed. Large binaries should use Git LFS or GitHub Releases where appropriate. Mark planned assets as `PENDING`; do not represent prompts as rendered assets.

## Versioning

Use semantic project package versions such as `v1.0.0`, `v1.1.0`. Each episode maintains its own version and changelog.

## License and rights

Unless a project directory states otherwise, all original creative materials in this repository are reserved works of their respective author. Do not assume an open-source license applies.
