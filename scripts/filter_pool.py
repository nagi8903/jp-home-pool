#!/usr/bin/env python3
"""Keep the first 12 non-public-vpn JP volunteer nodes as a Mihomo provider file."""
import sys
import yaml

src, dst = sys.argv[1], sys.argv[2]
with open(src, encoding="utf-8") as f:
    cfg = yaml.safe_load(f)
proxies = [p for p in cfg.get("proxies", []) if "pubvpn" not in p.get("name", "")]
proxies = proxies[:12]
if len(proxies) < 3:
    print(f"only {len(proxies)} volunteer nodes, refusing to overwrite", file=sys.stderr)
    sys.exit(1)
with open(dst, "w", encoding="utf-8") as f:
    yaml.safe_dump({"proxies": proxies}, f, allow_unicode=True, sort_keys=False)
print(f"wrote {len(proxies)} nodes to {dst}")
