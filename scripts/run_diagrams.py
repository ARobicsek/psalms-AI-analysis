# -*- coding: utf-8 -*-
"""Session 424: add verse diagrams to a finished guide (src/agents/diagram_placer.py), then rebuild its DOCX.

    python scripts/run_diagrams.py 85 --dry-run     # $0: the prompt's size and the places it lists
    python scripts/run_diagrams.py 85 --pdf         # GLM-5.4, ~20 cents, ~4 minutes; the guide's words do not change
    python scripts/run_diagrams.py 85 --force       # ask again although the guide has not changed
    python scripts/run_diagrams.py 85 --remove      # $0: take the diagrams out

PSALMS_OUTPUT_ROOT points it at a side folder, as for run_docx_only.py. The pipeline does this by itself
(STEP 5e; --no-diagrams turns it off)."""
import argparse
import json
import logging
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from dotenv import load_dotenv  # noqa: E402

from src.agents import diagram_placer as dp  # noqa: E402
from src.utils import verse_diagrams as vd  # noqa: E402
from src.utils.cost_tracker import CostTracker  # noqa: E402
from src.utils.debug_paths import psalm_output_dir  # noqa: E402


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("psalm", type=int)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--remove", action="store_true")
    ap.add_argument("--no-docx", action="store_true")
    ap.add_argument("--pdf", action="store_true")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    logging.basicConfig(level=logging.WARNING, format="%(message)s", stream=sys.stdout)
    log = logging.getLogger("diagrams")
    log.setLevel(logging.INFO)
    load_dotenv(ROOT / ".env")
    folder, stem = psalm_output_dir(a.psalm), f"psalm_{a.psalm:03d}_"
    files = [folder / f"{stem}edited_{n}.md" for n in ("intro", "verses")]
    if not all(f.exists() for f in files):
        sys.exit(f"no finished guide in {folder}")
    if a.dry_run:
        texts = [vd.strip(f.read_text(encoding="utf-8")) for f in files]
        prompt = dp.build_prompt(*texts, a.psalm)
        print(prompt[prompt.index("## PLACES TO LOOK AT"):prompt.index("## THE GUIDE")])
        print(f"{len(prompt):,} chars; {len(dp.number(*texts)[1])} numbered paragraphs")
        return
    if a.remove:
        for f in files:
            f.write_text(vd.strip(f.read_text(encoding="utf-8")), encoding="utf-8")
        vd.diagrams_file(folder, a.psalm).unlink(missing_ok=True)
        print("diagrams removed")
    else:
        tracker, cost_file = CostTracker(), folder / f"{stem}cost.json"
        if cost_file.exists():
            tracker.load_dict(json.loads(cost_file.read_text(encoding="utf-8")))
        snap = tracker.snapshot()
        try:
            figs = dp.DiagramPlacer(tracker, log).run(a.psalm, folder, reuse=not a.force)
        finally:                                               # a failed call is billed too
            stage = tracker.record_stage("verse diagrams", snap)
            if stage["models"]:
                cost_file.write_text(json.dumps(tracker.to_dict(), indent=2, ensure_ascii=False), encoding="utf-8")
        stats = folder / f"{stem}pipeline_stats.json"          # the methods page names the model
        if figs and stats.exists():
            d = json.loads(stats.read_text(encoding="utf-8"))
            d.setdefault("model_usage", {})["verse_diagrams"] = dp.MODEL
            stats.write_text(json.dumps(d, indent=2, ensure_ascii=False), encoding="utf-8")
        for n, f in enumerate(figs, 1):
            print(vd.placeholder(n, f), f"after P{f['after']}")
        print(f"{len(figs)} diagram(s), ${stage['cost_usd']:.3f}")
    if not a.no_docx:
        subprocess.run([sys.executable, str(ROOT / "scripts" / "run_docx_only.py"), str(a.psalm)]
                       + (["--pdf"] if a.pdf else []), check=True)


if __name__ == "__main__":
    main()
