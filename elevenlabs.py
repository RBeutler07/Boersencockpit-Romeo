"""ElevenLabs-Anbindung (natürliche KI-Stimmen) – nur Python-Standardbibliothek.
Der API-Schlüssel steht in der Datei `.env` im Projektordner:   ELEVENLABS_API_KEY=sk_...
(oder als Umgebungsvariable). Die Datei nie weitergeben oder ins Video-/Git-Repo packen.
"""
import base64, json, os, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
API = "https://api.elevenlabs.io/v1"
MODEL = "eleven_multilingual_v2"     # beste Qualität für Deutsch + englische Begriffe


def api_key():
    k = os.environ.get("ELEVENLABS_API_KEY")
    if k: return k.strip()
    p = os.path.join(HERE, ".env")
    if os.path.exists(p):
        for line in open(p, encoding="utf-8-sig"):
            line = line.strip()
            if line.startswith("ELEVENLABS_API_KEY"):
                return line.split("=", 1)[1].strip().strip('"').strip("'")
    return None


def _req(method, path, body=None, params=None, timeout=120):
    url = API + path + ("?" + urllib.parse.urlencode(params) if params else "")
    data = json.dumps(body).encode() if body is not None else None
    r = urllib.request.Request(url, data=data, method=method,
                               headers={"xi-api-key": api_key(), "Content-Type": "application/json", "Accept": "application/json"})
    try:
        with urllib.request.urlopen(r, timeout=timeout) as resp:
            return json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"ElevenLabs {e.code}: {e.read().decode(errors='replace')[:400]}") from None


def speak(text, voice_id, settings=None, previous_text=None, next_text=None):
    """-> (mp3-bytes, [(start_s, end_s, wort), ...])"""
    s = dict(stability=0.38, similarity_boost=0.8, style=0.35, use_speaker_boost=True, speed=1.08)
    s.update(settings or {})
    body = dict(text=text, model_id=MODEL, voice_settings=s, language_code="de")
    if previous_text: body["previous_text"] = previous_text   # für natürlichen Satzfluss
    if next_text: body["next_text"] = next_text
    j = _req("POST", f"/text-to-speech/{voice_id}/with-timestamps", body, {"output_format": "mp3_44100_128"})
    mp3 = base64.b64decode(j["audio_base64"])
    al = j.get("alignment") or j.get("normalized_alignment") or {}
    words, cur, t0, t1 = [], "", None, None
    for ch, a, b in zip(al.get("characters", []), al.get("character_start_times_seconds", []), al.get("character_end_times_seconds", [])):
        if ch.isspace():
            if cur: words.append((t0, t1, cur)); cur = ""
            continue
        if not cur: t0 = a
        cur += ch; t1 = b
    if cur: words.append((t0, t1, cur))
    return mp3, words


def shared_voices(language="de", gender="male", page_size=40, **extra):
    """Öffentliche Stimmen-Bibliothek durchsuchen (beliebteste zuerst)."""
    p = dict(page_size=page_size, language=language, gender=gender, sort="usage_character_count_1y", **extra)
    return _req("GET", "/shared-voices", params=p)["voices"]


def my_voices():
    return _req("GET", "/voices")["voices"]


def add_shared(public_owner_id, voice_id, name):
    """Bibliotheksstimme ins eigene Konto übernehmen (nötig, um sie per API zu nutzen)."""
    return _req("POST", f"/voices/add/{public_owner_id}/{voice_id}", dict(new_name=name))["voice_id"]


def subscription():
    return _req("GET", "/user/subscription")
