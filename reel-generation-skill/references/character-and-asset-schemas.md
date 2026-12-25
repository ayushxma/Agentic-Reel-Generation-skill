# Character, Environment & Asset Provenance Schemas

Use these lightweight JSON schemas for **Part-Wise Series**, recurring characters, and rights-aware production.

---

## 1. Canonical Character Record (`character_bible.json`)

Every recurring character must have one stable record reused across scenes and episodes:

```json
{
  "character_id": "char_001",
  "name": "Original Character Name",
  "role": "protagonist",
  "visual_description": "Age feel, silhouette, defining visual features",
  "proportions": "Height ratio, head-to-body style",
  "clothing_rules": "Consistent garments, accessories, forbidden swaps",
  "palette": ["#hex_primary", "#hex_secondary", "#hex_accent"],
  "personality": "2-4 traits guiding pose and expression",
  "voice_profile": {
    "engine": "native_ai | indicf5 | orpheus | elevenlabs",
    "tone": "warm / tense / curious / playful",
    "consent_verified": true
  },
  "allowed_variations": ["expression", "pose", "lighting"],
  "reference_asset_ids": ["asset_char_001_ref"],
  "rights_notes": "Original design — no copyrighted franchise likeness"
}
```

Do **not** recreate copyrighted TV/anime/film characters as original assets.

---

## 2. Environment Record (`environment_bible.json`)

```json
{
  "environment_id": "env_001",
  "name": "Location Name",
  "mood": "neela | laal | pattachitra | kitaab | kathputli",
  "lighting_direction": "left moon rim / warm right diya / overhead spotlight",
  "key_landmarks": ["landmark_1", "landmark_2"],
  "palette": ["#hex_bg", "#hex_mid", "#hex_highlight"],
  "reference_asset_ids": ["asset_env_001_ref"]
}
```

---

## 3. Asset Metadata & Provenance Record (`rights_report.json`)

Track every generated, user-uploaded, or sourced asset (image, clip, voice, music, SFX, font):

```json
{
  "asset_id": "asset_001",
  "project_id": "proj_001",
  "asset_type": "image | video_clip | voice | music | sfx | font",
  "filename": "scene_01_bg.jpg",
  "mime_type": "image/jpeg",
  "created_at": "YYYY-MM-DDTHH:MM:SSZ",
  "created_by_agent": "frame_asset_team",
  "source_type": "generated | user_uploaded | licensed_library | public_domain",
  "source_url": null,
  "creator": "project_owner | model_name",
  "license_name": "original | MIT | Apache-2.0 | GPL-3.0 | source-available | unknown",
  "commercial_use_allowed": true,
  "attribution_required": false,
  "modification_allowed": true,
  "model_name": null,
  "model_version": null,
  "prompt": null,
  "seed": null,
  "scene_ids": ["scene_01"],
  "character_ids": ["char_001"],
  "review_status": "approved | needs_review | rejected",
  "checksum": null
}
```

**Release gate:** Never silently approve an asset with `"license_name": "unknown"` for commercial publishing, and never clone a real person's voice without recorded consent.
