"""Preset templates for AI song cover generation workflows."""

COVER_PRESETS = {
    "acoustic_unplugged": {
        "style": "acoustic unplugged",
        "bpm_range": (90, 110),
        "vocal_tone": "warm intimate studio vocal",
        "instruments": ["acoustic guitar", "soft percussion"],
    },
    "synthwave_80s": {
        "style": "1980s synthwave",
        "bpm_range": (114, 122),
        "vocal_tone": "bright retro chorus vocal",
        "instruments": ["analog synth", "arpeggiated bass", "gated drums"],
    },
    "lofi_chill": {
        "style": "lo-fi chillhop",
        "bpm_range": (72, 84),
        "vocal_tone": "soft breathy vocal",
        "instruments": ["electric piano", "vinyl texture", "muted kick"],
    },
    "rock_anthem": {
        "style": "alternative rock anthem",
        "bpm_range": (126, 138),
        "vocal_tone": "energetic lead vocal",
        "instruments": ["overdriven electric guitar", "live drums", "bass"],
    },
}


def get_preset(name: str) -> dict:
    """Return a song cover preset by key."""
    if name not in COVER_PRESETS:
        raise KeyError(f"Unknown preset: {name}")
    return COVER_PRESETS[name]
