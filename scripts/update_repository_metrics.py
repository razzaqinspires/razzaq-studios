#!/usr/bin/env python3
"""Generate repository composition metrics and refresh README markers."""
from pathlib import Path
from collections import Counter
from datetime import datetime, timezone
import json, re

ROOT=Path(__file__).resolve().parents[1]
README=ROOT/"README.md"
OUT=ROOT/"documentation/repository-metrics.json"
IGNORE={".git",".github","__pycache__","node_modules",".venv"}
GROUPS={
 "Narrative & scripts":{".md",".txt",".fountain",".fdx",".docx"},
 "Visual & design":{".png",".jpg",".jpeg",".webp",".gif",".svg",".psd",".ai",".blend",".glb",".gltf"},
 "Audio & video":{".mp3",".wav",".m4a",".aac",".ogg",".mp4",".mov",".mkv",".srt",".vtt"},
 "Production & data":{".json",".jsonl",".csv",".yaml",".yml",".xml",".toml"},
 "Code & automation":{".py",".js",".ts",".tsx",".jsx",".sh",".bat",".ps1"},
}
WEIGHTS={"Narrative & scripts":2.0,"Visual & design":3.0,"Audio & video":4.0,"Production & data":2.5,"Code & automation":3.5,"Other":1.0}
COLORS={"Narrative & scripts":"#3182CE","Visual & design":"#805AD5","Audio & video":"#E53E3E","Production & data":"#D69E2E","Code & automation":"#319795","Other":"#718096"}

def classify(p):
 ext=p.suffix.lower()
 for name,exts in GROUPS.items():
  if ext in exts:return name
 return "Other"

def main():
 files=[p for p in ROOT.rglob("*") if p.is_file() and not any(x in IGNORE for x in p.relative_to(ROOT).parts) and p!=OUT]
 dirs={p.parent for p in files if p.parent!=ROOT}
 counts=Counter(classify(p) for p in files)
 total=len(files)
 size=sum(p.stat().st_size for p in files)
 points=sum(counts[k]*WEIGHTS[k] for k in WEIGHTS)
 complexity=round(points/total,2) if total else 0
 rows=[]
 for name,weight in WEIGHTS.items():
  n=counts[name]
  rows.append({"name":name,"files":n,"share_percent":round(n*100/total,1) if total else 0,"weight":weight,"weighted_points":round(n*weight,1),"color":COLORS[name]})
 ext=Counter(p.suffix.lower() or "[no extension]" for p in files)
 data={"generated_at_utc":datetime.now(timezone.utc).isoformat(timespec="seconds"),"total_files":total,"total_directories":len(dirs),"total_bytes":size,"total_mib":round(size/1048576,3),"complexity_index":complexity,"complexity_method":"Weighted mean of file category counts; narrative 2.0, visual 3.0, audio/video 4.0, production/data 2.5, code/automation 3.5, other 1.0. Heuristic only.","categories":rows,"top_extensions":[{"extension":k,"files":v,"share_percent":round(v*100/total,1) if total else 0} for k,v in ext.most_common(10)],"largest_files":[{"path":str(p.relative_to(ROOT)),"bytes":p.stat().st_size} for p in sorted(files,key=lambda p:p.stat().st_size,reverse=True)[:10]]}
 OUT.parent.mkdir(parents=True,exist_ok=True)
 OUT.write_text(json.dumps(data,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
 table="\n".join(f"| <span style=\"color:{r['color']}\">●</span> {r['name']} | {r['files']} | {r['share_percent']:.1f}% | {r['weight']:.1f}× | {r['weighted_points']:.1f} |" for r in rows)
 dominant=max(rows,key=lambda x:x["files"]) if total else {"name":"No files yet","share_percent":0}
 section=f"""<!-- REPOSITORY-METRICS:START -->
## Repository Intelligence — Live Inventory

<sub>Automatically calculated from files present in the default branch. Last generated: {data['generated_at_utc']} UTC.</sub>

| Repository measure | Current value |
|---|---:|
| **Files counted** | **{total:,}** |
| Directories containing files | {len(dirs):,} |
| Total file footprint | {data['total_mib']:.3f} MiB |
| Weighted composition index | **{complexity:.2f} / 4.00** |
| Largest discipline by file count | {dominant['name']} ({dominant['share_percent']:.1f}%) |

### Composition by production discipline

| Discipline | Files | Share of total | Weight | Weighted points |
|---|---:|---:|---:|---:|
{table}

**Color key:** <span style="color:#3182CE">● Blue</span> narrative/scripts · <span style="color:#805AD5">● Violet</span> visual/design · <span style="color:#E53E3E">● Red</span> audio/video · <span style="color:#D69E2E">● Gold</span> production/data · <span style="color:#319795">● Teal</span> code/automation · <span style="color:#718096">● Grey</span> other.

### Statistical method
- Share = discipline file count ÷ total counted files × 100.
- Weighted points = discipline file count × declared discipline weight.
- Composition index = sum of weighted points ÷ total files. This is a transparent heuristic describing the repository's file mix, not a measure of artistic quality.
- Only actual files are counted. Empty directories and manifest entries without files are excluded.
- Categories are mutually exclusive by extension. SRT/VTT are grouped with audio/video; JSON/CSV/YAML with production/data.

Machine-readable detail: [repository-metrics.json](documentation/repository-metrics.json). Regenerate locally with \`python scripts/update_repository_metrics.py\`.

<!-- REPOSITORY-METRICS:END -->"""
 text=README.read_text(encoding="utf-8")
 pattern=re.compile(r"<!-- REPOSITORY-METRICS:START -->.*?<!-- REPOSITORY-METRICS:END -->",re.S)
 if pattern.search(text): text=pattern.sub(lambda _:section,text)
 else: text=text.replace("## Current Creative Catalog",section+"\n\n## Current Creative Catalog")
 README.write_text(text,encoding="utf-8")

if __name__=="__main__": main()
