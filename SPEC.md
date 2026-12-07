# Extraction spec: one JSON file per target, `targets/<target>.json`

```json
{
 "target": "musty1864",
 "language": "en",
 "cipher_type": "letter | syllabic | nomenclator | mixed",
 "tokens": ["9", "1", "18", "..."],
 "key": {"9": "r", "1": "a", "18": "and", "57": ""},
 "claimed_plaintext": "grand fishing excursion frank give me ...",
 "n_tokens_unread": 0,
 "source_files": ["targets/musty1864/transcription_musty1864.tsv", "targets/musty1864/key.tsv"],
 "notes": "how tokens were split; anything uncertain"
}
```

## Fields

| field | meaning |
|---|---|
| `language` | ISO 639-1 code of the claimed plaintext |
| `cipher_type` | `letter`, `syllabic`, `nomenclator` or `mixed` |
| `tokens` | Cipher symbols only, in reading order, one entry per cipher unit (figure, code group or sign). Leave out cleartext words. |
| `key` | Every token type in `tokens` mapped to its claimed plaintext, lowercase a–z only. Nulls map to `""`. Tokens the claim leaves unread map to `"?"`. |
| `claimed_plaintext` | Optional: the claimed reading of the cipher part, as one string |
| `n_tokens_unread` | Number of token occurrences whose key value is `"?"` |
| `source_files` | Repository paths you read |
| `notes` | How tokens were split, and anything uncertain |

## Rules
- Derive everything **only** from the cyphersolver repository's data files: transcriptions, key tables, decryption or reading files, and NOTES.md.
- Never run their scripts.
- Never invent or "fix" values.
- If the reading has no explicit key file, reconstruct the key from an aligned token-by-token decryption **only if one exists** in the repo. Otherwise write `{"target": ..., "skip": "reason"}`.
- Lowercase the plaintext, strip accents, and keep letters a–z only.
- If one code group stands for a whole word (nomenclator), the key value is that word.
- Use `raw.githubusercontent.com/dbourdeau/cyphersolver/HEAD/<path>` to read files, and `tree.txt` (`~/cs-audit/raw/tree.txt`) for paths.
