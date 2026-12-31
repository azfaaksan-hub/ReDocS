"""ReDocS ProsePolish — Built-in Layer A invisible-Unicode & container metadata cleaner."""
from __future__ import annotations

import argparse
import io
import json
import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

import fitz

INVISIBLE_CHARS = {
    "\u200b",  # ZERO WIDTH SPACE
    "\u200c",  # ZERO WIDTH NON-JOINER
    "\u200d",  # ZERO WIDTH JOINER
    "\u200e",  # LRM
    "\u200f",  # RLM
    "\u202a", "\u202b", "\u202c", "\u202d", "\u202e",  # BIDI overrides
    "\u2060", "\u2061", "\u2062", "\u2063", "\u2064",  # Word joiners
    "\ufeff",  # BOM / ZWNBSP
    "\u00ad",  # SOFT HYPHEN
}
INVISIBLE_RE = re.compile("[" + "".join(INVISIBLE_CHARS) + "]")


def inspect_text_invisibles(text: str) -> int:
    return len(INVISIBLE_RE.findall(text))


def clean_text_invisibles(text: str) -> tuple[str, int]:
    hits = inspect_text_invisibles(text)
    if hits == 0:
        return text, 0
    return INVISIBLE_RE.sub("", text), hits


def inspect_and_clean_docx(path: Path, clean: bool = False, in_place: bool = False) -> dict:
    actions: list[str] = []
    invisible_hits = 0
    metadata_fields: list[str] = []

    raw = path.read_bytes()
    out_buf = io.BytesIO()

    with zipfile.ZipFile(io.BytesIO(raw), "r") as zin:
        names = zin.namelist()
        if clean:
            zout = zipfile.ZipFile(out_buf, "w", compression=zipfile.ZIP_DEFLATED)
        else:
            zout = None

        for name in names:
            data = zin.read(name)
            if name.startswith("customXml/"):
                metadata_fields.append(name)
                if clean:
                    actions.append(f"dropped {name}")
                continue

            if name == "[Content_Types].xml" and clean:
                txt = data.decode("utf-8", errors="ignore")
                new_txt = re.sub(r'<Override[^>]*PartName="/customXml/[^"]*"[^>]*/>', "", txt)
                if new_txt != txt:
                    actions.append("pruned customXml overrides in [Content_Types].xml")
                    data = new_txt.encode("utf-8")

            elif name == "word/_rels/document.xml.rels" and clean:
                txt = data.decode("utf-8", errors="ignore")
                new_txt = re.sub(r'<Relationship[^>]*Target="[^"]*customXml/[^"]*"[^>]*/>', "", txt)
                if new_txt != txt:
                    actions.append("pruned dangling customXml rels in document.xml.rels")
                    data = new_txt.encode("utf-8")

            elif name == "docProps/core.xml":
                txt = data.decode("utf-8", errors="ignore")
                for tag in ("dc:creator", "cp:lastModifiedBy", "dc:description"):
                    m = re.search(rf"<{tag}[^>]*>(.*?)</{tag}>", txt)
                    if m and m.group(1).strip():
                        metadata_fields.append(f"core.xml:{tag}")
                        if clean:
                            txt = re.sub(rf"(<{tag}[^>]*>).*?(</{tag}>)", r"\1\2", txt)
                            actions.append(f"scrubbed {tag}")
                data = txt.encode("utf-8")

            elif name == "docProps/app.xml":
                txt = data.decode("utf-8", errors="ignore")
                m = re.search(r"<Application[^>]*>(.*?)</Application>", txt)
                if m and m.group(1).strip():
                    metadata_fields.append("app.xml:Application")
                    if clean:
                        txt = re.sub(r"(<Application[^>]*>).*?(</Application>)", r"\1\2", txt)
                        actions.append("scrubbed app.xml:Application")
                data = txt.encode("utf-8")

            elif name.startswith("word/") and name.endswith(".xml"):
                txt = data.decode("utf-8", errors="ignore")
                cleaned_txt, hits = clean_text_invisibles(txt)
                invisible_hits += hits
                if clean and hits:
                    data = cleaned_txt.encode("utf-8")
                    actions.append(f"stripped {hits} invisible chars in {name}")

            if zout is not None:
                zout.writestr(name, data)

        if zout is not None:
            zout.close()

    out_path = path if in_place else path.with_name(f"{path.stem}.cleaned{path.suffix}")
    if clean:
        out_path.write_bytes(out_buf.getvalue())

    return {
        "file": str(path),
        "output": str(out_path) if clean else None,
        "format": "docx",
        "invisible_unicode_hits": invisible_hits,
        "metadata_flags": metadata_fields,
        "actions": actions,
    }


def inspect_and_clean_pdf(path: Path, clean: bool = False, in_place: bool = False) -> dict:
    doc = fitz.open(str(path))
    meta = {k: v for k, v in (doc.metadata or {}).items() if v}
    has_xmp = bool(doc.get_xml_metadata())
    actions: list[str] = []
    out_path = path if in_place else path.with_name(f"{path.stem}.cleaned{path.suffix}")

    if clean:
        doc.set_metadata({})
        doc.del_xml_metadata()
        actions.append("cleared PDF Info metadata and XMP packet")
        tmp = path.with_suffix(".tmp.pdf")
        doc.save(str(tmp), garbage=4, deflate=True)
        doc.close()
        tmp.replace(out_path)
    else:
        doc.close()

    return {
        "file": str(path),
        "output": str(out_path) if clean else None,
        "format": "pdf",
        "metadata_flags": list(meta.keys()) + (["xmp"] if has_xmp else []),
        "actions": actions,
    }


def inspect_and_clean_text(path: Path, clean: bool = False, in_place: bool = False) -> dict:
    txt = path.read_text(encoding="utf-8", errors="ignore")
    cleaned, hits = clean_text_invisibles(txt)
    out_path = path if in_place else path.with_name(f"{path.stem}.cleaned{path.suffix}")
    actions = []
    if clean:
        out_path.write_text(cleaned, encoding="utf-8")
        if hits:
            actions.append(f"stripped {hits} invisible Unicode chars")
    return {
        "file": str(path),
        "output": str(out_path) if clean else None,
        "format": "text",
        "invisible_unicode_hits": hits,
        "actions": actions,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="ReDocS ProsePolish Layer A & container hygiene tool")
    sub = parser.add_subparsers(dest="cmd", required=True)
    for name in ("inspect", "clean"):
        sp = sub.add_parser(name)
        sp.add_argument("path", help="Target .docx, .pdf, .md, or .txt file")
        if name == "clean":
            sp.add_argument("--in-place", action="store_true", help="Overwrite target file in place")

    args = parser.parse_args()
    p = Path(args.path).resolve()
    is_clean = args.cmd == "clean"
    in_place = getattr(args, "in_place", False)
    ext = p.suffix.lower()

    if ext == ".docx":
        res = inspect_and_clean_docx(p, clean=is_clean, in_place=in_place)
    elif ext == ".pdf":
        res = inspect_and_clean_pdf(p, clean=is_clean, in_place=in_place)
    else:
        res = inspect_and_clean_text(p, clean=is_clean, in_place=in_place)

    print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
