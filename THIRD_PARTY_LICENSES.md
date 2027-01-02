# Third-Party Open-Source Licenses & IP Attribution — `ReDocS`

**Report Document Skill (`ReDocS`)** and its standalone scientific library **`redocs-core`** are original works copyrighted by **Muhammad Azfa Al Aksan Munandar (`azfaaksan-hub`)** and distributed under the **MIT License** (see [LICENSE](./LICENSE)).

This document records all third-party open-source dependencies transparently to comply with open-source attribution obligations and Indonesian Copyright Registration (**e-HakCipta DJKI**, Law No. 28 of 2014).

---

## 1. `v2.0` Native Stack (`redocs-core` Rust Library + Flutter Native App) — 100% MIT / Apache-2.0 / BSD

| Component | Ecosystem | License | Purpose |
| :--- | :--- | :--- | :--- |
| `serde` / `serde_json` | Rust | MIT OR Apache-2.0 | Deterministic JSON/JSON-LD serialization |
| `sha2` | Rust | MIT OR Apache-2.0 | Cryptographic SHA-256 artifact provenance hashing |
| `zip` | Rust | MIT | Archive inspection & zero-path Web AI bundle creation |
| `quick-xml` | Rust | MIT | High-speed XXE-safe XML/OOXML `.docx` parsing |
| `rusqlite` (bundled SQLite) | Rust | MIT + Public Domain (SQLite) | Local-first SQLite WAL storage with crash recovery |
| `thiserror` | Rust | MIT OR Apache-2.0 | Structured library error typing |
| `Flutter` & `Dart SDK` | Dart/Flutter | BSD-3-Clause | Native Windows desktop & Android APK rendering |
| `flutter_rust_bridge` | Rust/Dart | MIT | Zero-overhead FFI bindings to `redocs-core` |

---

## 2. `v1.x` Python Skill Scripts (`skills/redocs/scripts/`)

| Package | License | Notes |
| :--- | :--- | :--- |
| `python-docx` | MIT | OOXML `.docx` generation & inspection |
| `lxml` | BSD-3-Clause | XML backend for `python-docx` |
| `matplotlib` | PSF / BSD-compatible | Scientific 300 DPI plotting |
| `Pillow` | MIT-CMU | Image handling & metadata stripping |
| `numpy` | BSD-3-Clause | Numerical array & regression computation |
| `fastapi` / `uvicorn` / `httpx` | MIT / BSD-3-Clause | Local v1.x companion studio API |
| `PyMuPDF` *(v1.x legacy — scheduled for replacement in v2.0)* | **AGPL-3.0** | Being replaced by MIT/Apache-2.0/BSD PDF tooling (`pypdf` / `pypdfium2` in Python CLI and `redocs-core` in Rust) to guarantee 100% MIT license purity for distributed binaries and DJKI IP filing. |

---

## 3. Originality Statement

All architecture, algorithms, specialist role prompts (`skills/redocs/`), verification workflows, `redocs-core` scientific modules, user interface designs, and visual illustrations (including the `Radnabot` mascot) are original expressions authored for the `ReDocS` project. Generic UX layout patterns are implemented from scratch without copying third-party source code, proprietary assets, or trademarks.
