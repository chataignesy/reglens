"""Download and parse the framework's additional sources (no LLM calls, live index untouched).

uv run python docs/mrm-framework/fetch_sources.py

Raw files go to data/raw/<id>/, parsed text to data/mrm/. Both are gitignored.
"""

from __future__ import annotations

import json
from datetime import date
from pathlib import Path

import reglens.ingest.download as dl
from reglens.config import PROJECT_ROOT
from reglens.ingest.chunks import ref_of
from reglens.ingest.eurlex import parse_xhtml
from reglens.sources import load_sources

HERE = Path(__file__).parent
OUT = PROJECT_ROOT / "data" / "mrm"
AS_OF = date(2027, 1, 1)


def pdf_text(path: Path) -> str:
    import pypdfium2 as pdfium

    pdf = pdfium.PdfDocument(path)
    return "\n".join(
        f"[[page {i + 1}]]\n{pdf[i].get_textpage().get_text_bounded()}" for i in range(len(pdf))
    ).replace("\r\n", "\n")


def main() -> None:
    dl.LOCK_FILE = HERE / "sources.lock.json"  # keep the corpus lock file unchanged
    OUT.mkdir(parents=True, exist_ok=True)
    for s in load_sources(HERE / "sources.yaml"):
        rec = dl.download(s, as_of=AS_OF)
        path = PROJECT_ROOT / rec["file"]
        if path.suffix == ".pdf":
            text = pdf_text(path)
            (OUT / f"{s.id}.txt").write_text(text, encoding="utf-8")
            size = f"{text.count('[[page ')} pages"
        else:
            units = parse_xhtml(path, base_celex="3" + s.celex[1:], chars_per_token=4)
            rows = [
                {
                    "ref": ref_of(u),
                    "article": u.article,
                    "paragraph": u.paragraph,
                    "point": u.point,
                    "title": u.title,
                    "text": u.text,
                }
                for u in units
                if u.kind == "article" and s.in_scope(u.article)
            ]
            with (OUT / f"{s.id}.jsonl").open("w", encoding="utf-8") as f:
                f.writelines(json.dumps(r, ensure_ascii=False) + "\n" for r in rows)
            size = f"{len(rows)} provisions"
        print(f"{s.id:<28}{rec['celex'] or '-':<22}{rec['bytes']:>12,} bytes  {size}", flush=True)


if __name__ == "__main__":
    main()
