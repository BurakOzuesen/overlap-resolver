from collections import defaultdict

DURATIONS = {
    "Futbol": 120,
}

def to_minutes(base):
    h, m, s = map(int, base.split(":"))
    return h * 60 + m

def fmt_time_24h(mins):
    h = (mins // 60) % 24
    m = mins % 60
    return f"{h:02d}:{m:02d}"

def build_schedule(matches):
    # Eventleri oluştur
    events = []
    for rank, m in enumerate(matches):
        start = to_minutes(m["time"])
        end = start + DURATIONS[m["sport"]]
        events.append({
            "name": m["name"],
            "sport": m["sport"],
            "rank": rank,
            "start": start,
            "end": end
        })

    # Sweep-line boundary’leri
    boundaries = []
    for ev in events:
        boundaries.append((ev["start"], "start", ev))
        boundaries.append((ev["end"], "end", ev))

    boundaries.sort(key=lambda x: (x[0], x[1] != "end"))

    active = []
    current = None
    current_start = None
    segments = []

    def pick():
        return min(active, key=lambda e: e["rank"]) if active else None

    for t, typ, ev in boundaries:
        if typ == "start":
            active.append(ev)
        else:
            if ev in active:
                active.remove(ev)

        new = pick()
        if new is not current:
            if current and t > current_start:
                segments.append({
                    "start": current_start,
                    "end": t,
                    "name": current["name"],
                    "sport": current["sport"]
                })
            current = new
            current_start = t

    return sorted(segments, key=lambda x: x["start"])

# ==========================
# 🔝 ÖNCELİK SIRASI (AYNI ZAMANDA LİSTE)
# ==========================
matches = [
    {"time": "14:30:00", "name": "Lazio vs Napoli", "sport": "Futbol"},
    {"time": "22:45:00", "name": "Inter vs Bologna", "sport": "Futbol"},
    {"time": "23:00:00", "name": "Deportivo vs Cadiz", "sport": "Futbol"},
    {"time": "18:00:00", "name": "Norwich City vs Stoke City", "sport": "Futbol"},
    {"time": "20:00:00", "name": "Hellas Verona vs Torino", "sport": "Futbol"},
    {"time": "15:00:00", "name": "Birmingham vs Coventry", "sport": "Futbol"},
    {"time": "19:00:00", "name": "Fas vs Tanzanya", "sport": "Futbol"},
    {"time": "19:15:00", "name": "Lorient vs Metz", "sport": "Futbol"},
    {"time": "18:15:00", "name": "Real Madrid vs Real Betis", "sport": "Futbol"},
    {"time": "22:00:00", "name": "Güney Afrika vs Kamerun", "sport": "Futbol"},
    {"time": "21:00:00", "name": "Santa Clara vs Porto", "sport": "Futbol"},
    {"time": "08:50:00", "name": "Adelaide (K) vs Central Coast (K)", "sport": "Futbol"},
    {"time": "16:00:00", "name": "Sevilla vs Levante", "sport": "Futbol"},
    {"time": "09:00:00", "name": "Melbourne (K) vs Sydney (K)", "sport": "Futbol"},
    {"time": "20:30:00", "name": "Alaves vs Real Oviedo", "sport": "Futbol"},
    {"time": "17:00:00", "name": "Marsilya vs Nantes", "sport": "Futbol"},
    {"time": "15:30:00", "name": "Leeds Utd vs Man Utd", "sport": "Futbol"},
]

segments = build_schedule(matches)

print("📺 İzleme Programı (kronolojik sıra)\n")
for s in segments:
    print(
        f"{fmt_time_24h(s['start'])} - {fmt_time_24h(s['end'])}  |  "
        f"{s['name']} ({s['sport']})"
    )
