# anotheropencc

**Stop turning correct Cantonese into incorrect Traditional Chinese.**

The fastest, most accurate **bidirectional** Simplified ⇄ Traditional Chinese (Hong Kong / Cantonese) converter — zero Python dependencies, powered by a pure Rust `cdylib` (`ctypes`) and a single 2.18 MB `mmap` neural model bundled directly in the wheel.

- **Most accurate:** 98.5% ambiguous-character accuracy (88.1% Macro-F1) on colloquial Cantonese, and **94.1% Macro-F1** on minimal pairs — beating OpenCC, `zhconv`, and Fanhuaji.
- **Fast & lightweight:** ~20.8M chars/s (`s2hk`) and ~40.9M chars/s (`hk2s`) batch throughput, < 3 MB peak RAM, < 0.1 ms cold start.
- **Zero dependencies:** Only the Python standard library (`ctypes`).

## Installation

```bash
pip install anotheropencc
```

Pre-built wheels (including the native Rust library and `anotheropencc.aocc` model) are provided for macOS (Apple Silicon & Intel), Linux (`x86_64` & `aarch64`), and Windows (`x86_64`).

## Quick Start

```python
import anotheropencc
from anotheropencc import Converter

# Module-level convenience functions
anotheropencc.s2hk("冲唔冲凉")       # "沖唔沖涼"
anotheropencc.hk2s("皇后像後邊等")    # "皇后像后边等"

# Reusable converter (recommended for batches / files / JSONL)
with Converter() as conv:
    conv.s2hk("佢系咪已经 send 咗 email")                      # "佢係咪已經 send 咗 email"
    conv.s2hk_batch(["冲唔冲凉", "干唔干净"])                  # ["沖唔沖涼", "乾唔乾淨"]
    conv.hk2s_batch(["乾隆皇帝去過江南，呢間房好乾淨"])         # ["乾隆皇帝去过江南，呢间房好干净"]
    conv.convert_file("in.txt", "out.txt", direction="s2hk")
    conv.convert_jsonl("in.jsonl", "out.jsonl", fields=["text", "response"])
```

## CLI

```bash
printf "冲唔冲凉\n干唔干净\n" | anotheropencc-py
printf "皇后像後邊等\n" | anotheropencc-py --hk2s
```

## Links

- [GitHub Repository & Benchmarks](https://github.com/ming030890/anotheropencc)
- [Free Online Converter (100% client-side)](https://ming030890.github.io/anotheropencc/)

## License

MIT
