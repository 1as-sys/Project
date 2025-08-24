# utils/helpers.py
import json
from pathlib import Path

def calc_totals(items, discount=0.0):
    subtotal = sum(p * q for p, g, q in items)
    gst_total = sum((p * (g/100)) * q for p, g, q in items)
    net = max(0, subtotal + gst_total - discount)
    return round(subtotal,2), round(gst_total,2), round(net,2)

def export_bill(order_id, payload, out_dir):
    out = Path(out_dir) / f"bill_{order_id}.json"
    with open(out, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)
