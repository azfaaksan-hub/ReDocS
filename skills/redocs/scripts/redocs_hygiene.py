"""ReDocS ProsePolish — Layer A invisible-Unicode, exotic-space, tag-char & container metadata cleaner (v0.7+ parity)."""
from __future__ import annotations

import argparse
import io
import json
import re
import zipfile
from pathlib import Path

import fitz

# Direct strip characters (excludes U+200B which is context-checked for spaceless scripts, and exotic spaces which normalize to ' ')
STRIP_INVISIBLES_RE = re.compile(
    "["
    "\u00ad"                  # SOFT HYPHEN
    "\u200c\u200d"            # ZWNJ, ZWJ
    "\u200e\u200f"            # LRM, RLM
    "\u202a-\u202e"           # BIDI embedding/override
    "\u2060-\u2064"           # Word joiners & invisible operators
    "\u2066-\u2069"           # BIDI isolates
    "\ufeff"                  # BOM / ZWNBSP
    "\ufe00-\ufe0f"           # Variation Selectors
    "\U000e0000-\U000e007f"   # Unicode Tag characters (hidden provenance tags)
    "\U000e0100-\U000e01ef"   # Variation Selectors Supplement
    "]"
)

# Exotic Unicode spaces -> normalized to standard ASCII space ' ' so adjacent words never fuse
EXOTIC_SPACES_RE = re.compile("[\u00a0\u1680\u2000-\u200a\u202f\u205f\u3000]")

# Spaceless Southeast Asian scripts (Thai, Lao, Myanmar, Khmer) where U+200B is a legitimate word-break hint
_SPACELESS_CHAR_CLASS = r"\u0e00-\u0eff\u1000-\u109f\u1780-\u17ff"
_ZWSP_RE = re.compile("\u200b")
_SPACELESS_NEIGHBOR_RE = re.compile(f"^[{_SPACELESS_CHAR_CLASS}]$")
_CDATA_SPLIT_RE = re.compile(r"(<!\[CDATA\[.*?\]\]>)", re.DOTALL)


def _is_legitimate_spaceless_zwsp(text: str, idx: int) -> bool:
    prev_ch = text[idx - 1] if idx > 0 else ""
    next_ch = text[idx + 1] if idx + 1 < len(text) else ""
    return bool(_SPACELESS_NEIGHBOR_RE.match(prev_ch) and _SPACELESS_NEIGHBOR_RE.match(next_ch))


def clean_text_invisibles(text: str) -> tuple[str, int]:
    """Strip hidden provenance Unicode, normalize exotic spaces to ' ', and preserve ZWSP inside spaceless scripts."""
    hits = 0

    if "\u200b" in text:
        out_chars: list[str] = []
        for i, ch in enumerate(text):
            if ch == "\u200b":
                if _is_legitimate_spaceless_zwsp(text, i):
                    out_chars.append(ch)
                else:
                    hits += 1
            else:
                out_chars.append(ch)
        text = "".join(out_chars)

    strip_matches = len(STRIP_INVISIBLES_RE.findall(text))
    if strip_matches:
        hits += strip_matches
        text = STRIP_INVISIBLES_RE.sub("", text)

    space_matches = len(EXOTIC_SPACES_RE.findall(text))
    if space_matches:
        hits += space_matches
        text = EXOTIC_SPACES_RE.sub(" ", text)

    return text, hits


def inspect_text_invisibles(text: str) -> int:
    _, hits = clean_text_invisibles(text)
    return hits


def clean_xml_preserving_cdata(xml_text: str) -> tuple[str, int]:
    """Clean Layer A invisibles across XML text while leaving <![CDATA[...]]> blocks byte-for-byte untouched."""
    if "<![CDATA[" not in xml_text:
        return clean_text_invisibles(xml_text)
    total_hits = 0
    parts = _CDATA_SPLIT_RE.split(xml_text)
    cleaned_parts: list[str] = []
    for part in parts:
        if part.startswith("<![CDATA[") and part.endswith("]]>"):
            cleaned_parts.append(part)
        else:
            c_part, h = clean_text_invisibles(part)
            total_hits += h
            cleaned_parts.append(c_part)
    return "".join(cleaned_parts), total_hits


def inspect_and_clean_docx(path: Path, clean: bool = False, in_place: bool = False) -> dict:
    actions: list[str] = []
    invisible_hits = 0
    metadata_fields: list[str] = []

    raw = path.read_bytes()
    out_buf = io.BytesIO()

    with zipfile.ZipFile(io.BytesIO(raw), "r") as zin:
        names = zin.namelist()
        zout = zipfile.ZipFile(out_buf, "w", compression=zipfile.ZIP_DEFLATED) if clean else None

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
                cleaned_txt, hits = clean_xml_preserving_cdata(txt)
                invisible_hits += hits
                if clean and hits:
                    data = cleaned_txt.encode("utf-8")
                    actions.append(f"stripped/normalized {hits} Layer A Unicode marks in {name}")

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
            actions.append(f"stripped/normalized {hits} Layer A Unicode marks")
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
