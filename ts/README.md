# anotheropencc

**Stop turning correct Cantonese into incorrect Traditional Chinese.**

Zero-dependency, context-aware **bidirectional** Simplified ⇄ Traditional Chinese (Hong Kong / Cantonese) converter in pure TypeScript — works in Node.js, Bun, Deno, and browsers with a single bundled 2.18 MB INT8 neural model (`anotheropencc.aocc`).

## Installation

```bash
npm install anotheropencc
```

## Quick Start

### Node.js / Bun / Deno

```ts
import fs from "node:fs";
import { AoccConverter } from "anotheropencc";

const modelUrl = new URL(import.meta.resolve("anotheropencc/model"));
const conv = AoccConverter.fromBytes(fs.readFileSync(modelUrl));

console.log(conv.s2hk("冲唔冲凉")); // 沖唔沖涼
console.log(conv.s2hk("干唔干净")); // 乾唔乾淨
console.log(conv.hk2s("乾隆皇帝去過江南，呢間房好乾淨")); // 乾隆皇帝去过江南，呢间房好干净
```

### Browser

```ts
import { AoccConverter } from "anotheropencc";

const resp = await fetch("/path/to/anotheropencc.aocc");
const conv = AoccConverter.fromBytes(await resp.arrayBuffer());

console.log(conv.s2hk("佢系咪已经 send 咗 email")); // 佢係咪已經 send 咗 email
```

## Links

- [GitHub Repository & Benchmarks](https://github.com/ming030890/anotheropencc)
- [Free Online Converter (100% client-side)](https://ming030890.github.io/anotheropencc/)

## License

MIT
