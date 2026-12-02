<div align="center">

# RAZZAQ STUDIOS

### ORIGINAL STORIES · CINEMA · ANIMATION · WORLDBUILDING

**An independent creative archive for stories imagined, written, and produced by Arifi Razzaq.**

[![Repository](https://img.shields.io/badge/GitHub-razzaq--studios-181717?logo=github)](https://github.com/razzaqinspires/razzaq-studios)
[![Owner](https://img.shields.io/badge/Creator-Arifi%20Razzaq-c8a96a)](https://github.com/razzaqinspires)
[![License](https://img.shields.io/badge/Rights-All%20Rights%20Reserved-8b6f47)]
[![Catalog](https://img.shields.io/badge/Works-Original%20Creative%20Projects-26354a)]

*Every world begins with an idea. Every story deserves a place to live.*

</div>

---

## The Studio

**Razzaq Studios** is the central creative repository for original narrative and screen-based works developed under the creative direction of **Arifi Razzaq**. It brings together story development, screenwriting, cinematic planning, character design, worldbuilding, visual development, animation direction, sound, and production records in one structured archive.

This repository is designed as a long-term home for original intellectual property—not merely a collection of scripts. Each project is organized so that its story canon, creative decisions, source material, production assets, and release history can be understood and continued over time.

### Creative disciplines

| Discipline | Scope |
|---|---|
| Story development | Concepts, loglines, synopsis, themes, plot architecture |
| Screenwriting | Series bibles, episode scripts, scene breakdowns, dialogue |
| Worldbuilding | Lore, locations, factions, rules, chronology, continuity |
| Character development | Character bibles, visual identity, costume and expression references |
| Visual development | Concept art, environments, props, key art, storyboard |
| Film and animation | Shot design, camera language, motion prompts, animatics |
| Sound and post-production | Voice, dialogue timing, music, SFX, subtitles, editing |
| Production archive | Asset manifests, provenance, QC, versioned releases |

---

## Studio Map

The directory structure separates the studio-wide catalog from individual titles and their production packages.

```mermaid
flowchart TD
    A["RAZZAQ STUDIOS"] --> B["STORY PROJECTS"]
    A --> C["FILM PROJECTS"]
    A --> D["ANIMATION SERIES"]
    A --> E["SHARED LIBRARY"]
    A --> F["STUDIO DOCUMENTATION"]
    B --> G["PALUNG WAKTU"]
    G --> H["EPISODE 01"]
    H --> H1["Screenplay"]
    H --> H2["Characters"]
    H --> H3["Environments"]
    H --> H4["Spirits & VFX"]
    H --> H5["Props"]
    H --> H6["Storyboard"]
    H --> H7["Audio & Subtitles"]
    H --> H8["Animation"]
    H --> H9["Production & QC"]
```

### Repository tree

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
├── CONTRIBUTING.md
└── README.md
```

---

## Production Intelligence

The production overview is an automatically recalculated statistical inventory—not a lifecycle diagram or decorative chart. It compares the actual file composition across every project and episode in this repository.

The dashboard reports total files, folders containing files, storage footprint, discipline shares, the dominant asset category, and a weighted composition index. It also exposes extension distribution and the largest files in the machine-readable report.

<!-- REPOSITORY-METRICS:START -->
## Repository Intelligence — Live Inventory

<sub>Automatically calculated from files present in the default branch. Last generated: 2026-12-02T12:54:45+00:00 UTC.</sub>

| Repository measure | Current value |
|---|---:|
| **Files counted** | **16** |
| Directories containing files | 13 |
| Total file footprint | 0.022 MiB |
| Weighted composition index | **2.12 / 4.00** |
| Largest discipline by file count | Narrative & scripts (87.5%) |

### Composition by production discipline

| Discipline | Files | Share of total | Weight | Weighted points |
|---|---:|---:|---:|---:|
| <span style="color:#3182CE">●</span> Narrative & scripts | 14 | 87.5% | 2.0× | 28.0 |
| <span style="color:#805AD5">●</span> Visual & design | 0 | 0.0% | 3.0× | 0.0 |
| <span style="color:#E53E3E">●</span> Audio & video | 0 | 0.0% | 4.0× | 0.0 |
| <span style="color:#D69E2E">●</span> Production & data | 1 | 6.2% | 2.5× | 2.5 |
| <span style="color:#319795">●</span> Code & automation | 1 | 6.2% | 3.5× | 3.5 |
| <span style="color:#718096">●</span> Other | 0 | 0.0% | 1.0× | 0.0 |

**Color key:** <span style="color:#3182CE">● Blue</span> narrative/scripts · <span style="color:#805AD5">● Violet</span> visual/design · <span style="color:#E53E3E">● Red</span> audio/video · <span style="color:#D69E2E">● Gold</span> production/data · <span style="color:#319795">● Teal</span> code/automation · <span style="color:#718096">● Grey</span> other.

### Statistical method
- Share = discipline file count ÷ total counted files × 100.
- Weighted points = discipline file count × declared discipline weight.
- Composition index = sum of weighted points ÷ total files. This is a transparent heuristic describing the repository's file mix, not a measure of artistic quality.
- Only actual files are counted. Empty directories and manifest entries without files are excluded.
- Categories are mutually exclusive by extension. SRT/VTT are grouped with audio/video; JSON/CSV/YAML with production/data.

Machine-readable detail: [repository-metrics.json](documentation/repository-metrics.json). Regenerate locally with \`python scripts/update_repository_metrics.py\`.

<!-- REPOSITORY-METRICS:END -->

### How the accounting works

Each actual file is assigned to exactly one discipline based on its extension. The dashboard calculates:

- **Total inventory:** number of files present in the repository working tree.
- **Share percentage:** files in a discipline divided by all counted files, multiplied by 100.
- **Weighted points:** discipline file count multiplied by its declared complexity weight.
- **Composition index:** sum of weighted points divided by total files.
- **Dominant discipline:** the category containing the largest number of files.

The weights are explicit heuristics for comparing the repository's production mix, not a claim that one creative discipline is objectively harder or more valuable than another. Red identifies audio/video assets; blue identifies narrative and script files; violet identifies visual assets; gold identifies production data; teal identifies code and automation.

The inventory refreshes after commits to the default branch through GitHub Actions. To refresh locally, run `python scripts/update_repository_metrics.py`. The generated data is stored in [documentation/repository-metrics.json](documentation/repository-metrics.json).

---

## Current Creative Catalog

| Work | Format | Repository location | Current record |
|---|---|---|---|
| **PALUNG WAKTU** | Original fantasy / isekai / mystery short-drama series | [stories/palung-waktu](stories/palung-waktu/README.md) | Episode 01 production specification |

### Featured work — PALUNG WAKTU

**Episode 01: Gadis di Ujung Waktu**

A young man awakens in an unfamiliar world, encounters a mysterious guardian, and activates an ancient timepiece whose awakening appears connected to the world's approaching destruction.

The episode archive is arranged around screenplay, character identity, environments, supernatural effects, props, storyboard, audio, subtitles, animation, and production control.

[Open the PALUNG WAKTU project](stories/palung-waktu/README.md) · [Open Episode 01](stories/palung-waktu/episode-01/README.md)

**Production status is maintained inside the episode README and its asset manifest.** Documentation being available does not imply that all image, audio, animation, or final-video assets have been rendered.

---

## Studio Structure & File Counting

The repository uses two complementary records:

- `PROJECT_INDEX.json` — catalog of creative works and their canonical paths.
- Project-level `README.md` and asset manifests — production scope, deliverable inventory, and status.

### Counting policy

| Metric | Counting rule |
|---|---|
| Projects | Unique project records in `PROJECT_INDEX.json` |
| Episodes | Episode directories registered within a project |
| Script files | Actual screenplay, dialogue, scene, and narrative source files |
| Character assets | Actual character reference files, indexed by character ID |
| Environment assets | Actual environment plates and reference files |
| Prop assets | Actual prop reference/render files |
| Storyboard frames | Unique shot-frame files indexed by Shot ID |
| Animation clips | Rendered video clips indexed by Shot ID |
| Audio assets | Source and processed audio files, distinguished by role |
| Pending assets | Manifest entries with status `PENDING` |
| Completed assets | Manifest entries with status `DONE` and a verified file path |

For repeatable inventory, update the relevant `asset-manifest.json` and `PROJECT_INDEX.json` in the same change as the files. Where a project adds an automated inventory script, document its command and make the report reproducible from the repository tree.

---

## Creative Integrity, Copyright & Usage

© **Arifi Razzaq. All rights reserved.**

Unless a project-specific notice says otherwise, original stories, screenplays, characters, fictional worlds, plot structures, dialogue, artwork, designs, production documents, and other original creative materials in this repository are reserved to their respective author or rights holder.

**No blanket open-source license is granted by the presence of this public repository.** Public visibility allows people to view the material on GitHub; it does not automatically grant permission to reproduce, republish, adapt, commercialize, train a dataset on, or distribute the works.

### Attribution and permissions

- Do not remove author credits, provenance notes, or copyright notices.
- Do not present studio works or characters as your own.
- Do not redistribute substantial project materials or derivative adaptations without prior written permission from the relevant rights holder.
- Third-party material, if any, remains subject to its own license and attribution terms.
- A project-level license or rights notice takes precedence for that specific project when it clearly identifies the covered material.
- For permission, collaboration, licensing, or commercial enquiries, contact the repository owner through the GitHub profile.

### Source and asset provenance

When adding contributed or generated material, record its origin, creator/provider, creation date where known, license/permission basis, source reference, and file hash where practical. Preserve original contributed bytes in a dedicated source area when authorized; do not silently overwrite source files.

---

## Support the Studio

Razzaq Studios is an independent creative effort. Following the work and voluntary contributions help support future writing, visual development, sound production, and independent film projects.

<div align="center">

### Follow the creative work

[![Instagram](https://img.shields.io/badge/Instagram-@ar.zzq-E4405F?style=for-the-badge&logo=instagram&logoColor=white)](https://instagram.com/ar.zzq)

### Support independent production

[![Saweria](https://img.shields.io/badge/Support%20via-Saweria-5B73E8?style=for-the-badge)](https://saweria.co/arifirazzaqofficial)

[Instagram — @ar.zzq](https://instagram.com/ar.zzq) · [Saweria — Support Razzaq Studios](https://saweria.co/arifirazzaqofficial)

*Every contribution is voluntary and helps sustain independent creative production.*

</div>

---

## Repository Governance

- Keep each work inside its appropriate top-level category.
- Keep each episode's source documents and assets inside its own episode directory.
- Preserve canonical files; put alternatives and revisions in clearly versioned locations.
- Use stable IDs for characters, sets, props, VFX, shots, and audio cues.
- Keep production statuses explicit: `SPECIFICATION_READY`, `PENDING`, `NEEDS_REVIEW`, or `DONE`.
- Update README, project index, manifests, and changelog when the repository structure or project state changes.
- Never commit credentials, access tokens, private personal information, or media without the necessary rights.
- Use Git LFS or GitHub Releases for large binary deliverables where appropriate.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the contribution and production rules.

---

<div align="center">

**RAZZAQ STUDIOS**  
*An archive of worlds, stories, and images yet to be brought to life.*

[GitHub Repository](https://github.com/razzaqinspires/razzaq-studios) · [Instagram](https://instagram.com/ar.zzq) · [Support](https://saweria.co/arifirazzaqofficial)

</div>
