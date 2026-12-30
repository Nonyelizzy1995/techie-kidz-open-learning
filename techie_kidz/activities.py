def counting_activity(max_number=5):
    if max_number < 1: raise ValueError("max_number must be at least 1")
    rows="".join(f"<p>{'⭐'*n} &nbsp; How many stars? ____</p>" for n in range(1,max_number+1))
    return page("Count-a-Lot: How many?", rows)

def sorting_activity():
    return page("Sort-a-Saurus: Big or small?", "<p>Circle the BIG ones: 🐘 🐭 🦁 🐜 🐳 🐝</p><p>Circle the SMALL ones: 🐘 🐭 🦁 🐜 🐳 🐝</p>")

def chart_activity():
    return page("Picture-Perfect: Favourite fruit chart", "<p>Colour one box for each fruit you like.</p><table border=1 cellpadding=12><tr><td>🍎 Apple</td><td></td><td></td><td></td></tr><tr><td>🍌 Banana</td><td></td><td></td><td></td></tr><tr><td>🍊 Orange</td><td></td><td></td><td></td></tr></table>")

def page(title, body):
    return f"<!doctype html><html><head><meta charset='utf-8'><title>{title}</title><style>body{{font-family:Arial,sans-serif;font-size:28px;line-height:1.6;margin:48px}}h1{{color:#145a5a}}</style></head><body><h1>{title}</h1>{body}</body></html>"
