# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**JohnDocs** converts John's Google Docs rehabilitation protocols into structured JSON for the PAB (chiropractic practice management) exercise library.

**Current Status**: Production-ready
- **24 protocols** processed (649 exercises total)
- **UUID-based identifiers** for exercises
- **Structured step-by-step instructions** for AI voice coaching
- **Google Docs API integration** for automatic fetching
- **One JSON file per protocol** architecture

---

## Quick Links

- **📖 Monorepo Root**: [`../CLAUDE.md`](../CLAUDE.md) - Project overview and integration patterns
- **📖 Native App**: [`../native/CLAUDE.md`](../native/CLAUDE.md) - How exercise protocols are integrated in the app
- **📖 MLX Training**: [`../mlx/.claude/README.md`](../mlx/.claude/README.md) - MLX model training workflow

---

## Repository Structure

```
johndocs/
├── source/                  # Source .txt files from Google Docs
│   └── SOAPB_Ref*.txt       # 24 protocol files
├── scripts/                 # Python processing tools
│   ├── convert.py           # Main conversion script
│   └── fetch_from_google.py # Google Docs API client
├── output/                  # Generated JSON files
│   ├── protocols/           # Individual protocol JSON (one per protocol)
│   ├── library_index.json   # Metadata index
│   └── exercise_library_merged.json  # Optional: all protocols combined
└── docs/                    # Documentation
    ├── EXERCISE_LIBRARY_ARCHITECTURE.md  # Complete implementation guide
    ├── google-docs-setup.md              # Google API setup
    └── architecture-decisions.md         # Design rationale
```

## Common Commands

### Process Protocols

**Process all protocols** (recommended workflow):
```bash
cd johndocs
uv run python scripts/convert.py --all
```

Generates:
- Individual JSON files: `output/protocols/SOAPB_RefXX_*.json`
- Index file: `output/library_index.json`

**Process single protocol**:
```bash
uv run python scripts/convert.py source/SOAPB_Ref13_Rehab_AnkleSprain.txt
```

**Also create merged file** (all protocols combined):
```bash
uv run python scripts/convert.py --all --merge
```

Creates additional file: `output/exercise_library_merged.json`

### Fetch from Google Docs

**One-time authentication** (requires Google Cloud setup):
```bash
uv run python scripts/fetch_from_google.py --auth
```

**Fetch all protocols from Google Docs**:
```bash
uv run python scripts/fetch_from_google.py --all
```

**Complete workflow** (fetch latest + convert):
```bash
cd johndocs
uv run python scripts/fetch_from_google.py --all
uv run python scripts/convert.py --all
```

### Validation

**Validate JSON syntax**:
```bash
# Check all protocols are valid JSON
for file in output/protocols/*.json; do
    python -m json.tool "$file" > /dev/null && echo "✅ $file" || echo "❌ $file"
done
```

**Verify unique exercise IDs**:
```bash
# Should return empty (no duplicates)
jq -r '.exercises[].exerciseID' output/protocols/*.json | sort | uniq -d
```

**Count total exercises**:
```bash
jq -r '.exercises | length' output/protocols/*.json | paste -sd+ | bc
```

## Key Architecture Patterns

### 1. One JSON Per Protocol

**Design Decision**: Individual JSON files instead of one massive file.

**Benefits**:
- **Testing Isolation**: Test protocols independently
- **Git-Friendly**: Clean diffs when protocols update
- **Lazy Loading**: App can load protocols on-demand
- **Incremental Updates**: Update one protocol without regenerating all
- **Parallel Processing**: Process multiple protocols concurrently

See: `docs/architecture-decisions.md` for complete rationale

### 2. UUID-Based Exercise IDs

**Format**: `"exerciseID": "da453b4d-b64e-49af-a926-320ae7fedae7"`

**Rationale**:
- Zero collisions across 649 exercises
- Protocol-independent (IDs don't break if protocol metadata changes)
- Database-ready (compatible with SwiftData UUID fields)
- Future-proof (add exercises without checking existing IDs)

### 3. Structured Instructions for AI

**Format**: Step objects instead of string arrays
```json
"instructions": [
  {
    "step": 1,
    "instruction": "Sit comfortably with leg extended..."
  },
  {
    "step": 2,
    "instruction": "Use your big toe to trace letters A through Z..."
  }
]
```

**Enables**:
- AI voice coaching ("Step 2 of 5...")
- Siri Shortcuts integration ("Read next step")
- Progress tracking
- Video timestamp sync

See: `docs/structured-instructions-ai.md` for AI integration guide

### 4. Source Traceability

Every exercise links back to John's original Google Doc:
```json
"sourceFile": "SOAPB_Ref13_Rehab_AnkleSprain.txt",
"sourceProtocol": "Ankle Sprain / Instability Rehabilitation"
```

**Philosophy**: John's Google Docs are the single source of truth. Never edit exercises directly in JSON—always update source Google Docs first.

## JSON Schema Structure

### Protocol JSON
```json
{
  "protocol_ref": "ref13",
  "protocol_name": "Ankle Sprain / Instability Rehabilitation",
  "source_file": "SOAPB_Ref13_Rehab_AnkleSprain.txt",
  "version": "1.0.0",
  "last_updated": "2025-10-21T16:05:57.433509",
  "schema_version": "1.0",
  "phases": 4,
  "total_exercises": 32,
  "exercises": [
    {
      "exerciseID": "da453b4d-b64e-49af-a926-320ae7fedae7",
      "name": "Ankle Alphabet (Seated or Supine)",
      "category": "ROM",
      "purpose": "Promote active range of motion...",
      "instructions": [{"step": 1, "instruction": "..."}],
      "positions": ["Seated", "Supine"],
      "bodyRegions": ["Ankle"],
      "equipmentNeeded": ["None"],
      "dosage": {
        "sets": "1-2 rounds",
        "reps": "Complete alphabet",
        "frequency": "2-3x/day",
        "duration": "1-2 minutes per set"
      },
      "difficulty": 1,
      "sourceFile": "SOAPB_Ref13_Rehab_AnkleSprain.txt",
      "sourceProtocol": "Ankle Sprain / Instability Rehabilitation"
    }
  ]
}
```

### Library Index
```json
{
  "version": "1.0.0",
  "last_updated": "2025-10-21T16:05:57.433509",
  "total_protocols": 24,
  "total_exercises": 649,
  "protocols": [
    {
      "protocol_ref": "ref13",
      "protocol_name": "Ankle Sprain / Instability Rehabilitation",
      "source_file": "SOAPB_Ref13_Rehab_AnkleSprain.txt",
      "output_file": "SOAPB_Ref13_Rehab_AnkleSprain.json",
      "exercise_count": 32,
      "phases": 4
    }
  ]
}
```

## Workflow: Adding/Updating Protocols

### Option A: Automatic (Recommended)
**When John updates protocols in Google Docs:**
```bash
cd johndocs
uv run python scripts/fetch_from_google.py --all  # Fetch latest
uv run python scripts/convert.py --all            # Convert to JSON
git add source/ output/
git commit -m "Update protocols from John's Google Docs"
```

### Option B: Manual
**When John exports a protocol as .txt:**
```bash
# 1. Copy to source directory (keep exact name from Google Drive)
cp ~/Downloads/NewProtocol.txt source/SOAPB_RefXX_Rehab_Description.txt

# 2. Convert to JSON
cd johndocs
uv run python scripts/convert.py --all

# 3. Commit
git add source/ output/
git commit -m "Add [Protocol Name] to exercise library (XX exercises)"
```

## Python Dependencies

Managed via `uv` package manager (see `pyproject.toml`):
- `click` - CLI interface
- `google-auth-oauthlib` - Google API authentication
- `google-auth-httplib2` - Google API HTTP client
- `google-api-python-client` - Google Docs API

**Install dependencies**:
```bash
# uv automatically installs dependencies when running scripts
uv run python scripts/convert.py --all
```

## Integration with PAB App

**Current Status**: NOT YET INTEGRATED - Exercise library exists as standalone data

**Planned Integration**: Reference Library UI card (similar to existing Dermatomes, Myotomes, ROM reference cards)

**Future Workflow**:
1. Load JSON files from app bundle
2. Parse into SwiftData models on first launch
3. Enable search, filtering, favorites
4. Add patient assignment tracking later

See: `docs/EXERCISE_LIBRARY_ARCHITECTURE.md` for complete integration planning

## Git Workflow

### Tracked Files
- `source/` - John's source protocols (tracked)
- `scripts/` - Conversion scripts (tracked)
- `output/` - Generated JSON files (tracked)
- `docs/` - Documentation (tracked)

### Ignored Files (Security)
- `credentials/` - Google API credentials (NEVER COMMIT)
- `protocols.json` - Google Doc ID mapping (NEVER COMMIT)
- `.venv/` - Python virtual environment
- `__pycache__/` - Python cache

## Documentation

**Essential Reading**:
- `README.md` - Quick start guide
- `EXERCISE_LIBRARY_ARCHITECTURE.md` - Complete implementation details
- `architecture-decisions.md` - Why one JSON per protocol
- `google-docs-setup.md` - Google API configuration

**Current Status**:
- `STATUS.md` - Protocol processing status and statistics

## Related Projects

This is part of the **Chiro** project:
- `johndocs/` - Clinical content processing (this repository)
- `native/pab/` - SwiftUI app for chiropractic practice management
- `mlx/` - Machine learning model training for ICD-10, CPT, and vertebral coding

## Troubleshooting

**"No protocol files found"**:
- Check files are in `source/` directory
- Verify files match `SOAPB_Ref*.txt` pattern
- Check file extension is `.txt` (not `.text`)

**Google API authentication fails**:
- See `docs/google-docs-setup.md` for OAuth setup
- Run `uv run python scripts/fetch_from_google.py --auth`

**JSON parsing errors**:
- Run `uv run python scripts/convert.py --all` to regenerate
- Use `python -m json.tool FILE.json` to validate specific file

**Duplicate exercise IDs** (should not happen with UUIDs):
```bash
jq -r '.exercises[].exerciseID' output/protocols/*.json | sort | uniq -d
```
