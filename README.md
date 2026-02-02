# Chiro Protocols

**Purpose:** Convert rehabilitation protocols from Google Docs into structured JSON for the PAB exercise library.

**Current Status**: Production-ready
- **24 protocols** processed
- **649 exercises** with UUID identifiers
- **Structured step-by-step instructions** for AI voice coaching
- **Google Docs API integration** for automatic fetching
- **One JSON file per protocol** architecture

See `docs/EXERCISE_LIBRARY_ARCHITECTURE.md` for complete implementation details.

## Directory Structure

```
chiro-protocols/
├── source/                  # Source .txt files from Google Docs
│   ├── SOAPB_Ref8_Rehab_NeckPain.txt
│   ├── SOAPB_Ref13_Rehab_AnkleSprain.txt
│   └── ... (24 protocols total)
├── scripts/                 # Python processing tools
│   ├── convert.py           # Main conversion script
│   └── fetch_from_google.py # Google Docs API client
├── output/                  # Generated JSON files
│   ├── protocols/           # Individual protocol JSON files (one per protocol)
│   │   ├── SOAPB_Ref8_Rehab_NeckPain.json
│   │   ├── SOAPB_Ref13_Rehab_AnkleSprain.json
│   │   └── ... (24 total)
│   ├── library_index.json               # Metadata index
│   └── exercise_library_merged.json     # Optional: all protocols merged
├── docs/                    # Documentation
│   ├── EXERCISE_LIBRARY_ARCHITECTURE.md # Complete implementation guide
│   ├── google-docs-setup.md             # API setup instructions
│   ├── structured-instructions-ai.md    # AI voice coaching guide
│   └── architecture-decisions.md        # Design rationale
├── credentials/             # (gitignored) Google API credentials
├── protocols.json           # (gitignored) Google Doc ID mapping
├── pyproject.toml           # Python dependencies (uv)
└── README.md                # This file
```

## Workflow

### Option A: Automatic (Recommended) - Fetch from Google Docs

**One-time setup:**
1. Complete Google Cloud setup (see `docs/google-docs-setup.md`)
2. Create `protocols.json` with Google Doc IDs
3. Authenticate once

**Every time John updates:**
```bash
# Fetch latest protocols from Google Docs
uv run python scripts/fetch_from_google.py --all

# Convert to JSON
uv run python scripts/convert.py --all
```

**Benefits:**
- Always get latest version
- No manual downloads
- Consistent naming

### Option B: Manual - Download from Google Docs

John exports Google Doc as plain text (.txt) and provides it to you:

```bash
# Copy to source directory with standardized naming
# Pattern: refXX-rehab-description.txt (all lowercase, hyphens)
cp ~/Downloads/NewProtocol.txt source/refXX-rehab-description.txt
```

**Naming Convention:**
- Format: `refXX-rehab-[description].txt`
- Use lowercase
- Use hyphens between words
- Examples:
  - `ref8-rehab-neck-pain.txt`
  - `ref31-rehab-vestibular-balance.txt`
  - `ref13-rehab-ankle-sprain.txt`

### 2. Convert to JSON

**Process all protocols** (recommended):

```bash
uv run python scripts/convert.py --all
```

This generates:
- Individual JSON files in `output/protocols/`
- Index file: `output/library_index.json`

**Process single protocol:**

```bash
uv run python scripts/convert.py source/ref8-rehab-neck-pain.txt
```

**Also create merged file** (all protocols combined):

```bash
uv run python scripts/convert.py --all --merge
```

This additionally creates `output/exercise_library_merged.json`

### 3. Validate Output

Check that JSON is valid and complete:

```bash
uv run python scripts/validate.py output/exercise_library_v1.json
```

### 4. Commit

```bash
git add source/ output/
git commit -m "Add [Protocol Name] exercises from John's docs"
```

## Key Features

### UUID-Based Exercise IDs
- **Globally unique identifiers** across 649 exercises
- **Zero collisions** verified
- **Protocol-independent** - stable IDs even if protocol metadata changes

```json
"exerciseID": "da453b4d-b64e-49af-a926-320ae7fedae7"
```

### Structured Instructions for AI Voice Coaching
Instructions stored as step objects with explicit step numbers:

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

Enables AI voice coaching, Siri Shortcuts integration, progress tracking, and video timestamp sync.

See: `docs/structured-instructions-ai.md` for AI integration guide.

### Source Traceability
Every exercise links back to the original Google Doc:

```json
"sourceFile": "SOAPB_Ref13_Rehab_AnkleSprain.txt",
"sourceProtocol": "Ankle Sprain / Instability Rehabilitation"
```

### One JSON Per Protocol Architecture
- **Testing Isolation** - Test individual protocols
- **Git-Friendly** - Clean diffs when protocols update
- **Lazy Loading** - App loads protocols on-demand
- **Incremental Updates** - Update one protocol at a time

See: `docs/architecture-decisions.md` for complete rationale.

## Philosophy

**Single Source of Truth:** Google Docs

- Clinical content (exercises, protocols, dosages) is maintained in Google Docs
- Google Docs version history tracks all changes
- This repository processes and formats that content into structured JSON
- **Never edit exercises directly in JSON** - always update source Google Docs
- Every exercise includes `sourceFile` field for traceability back to the original protocol

## Documentation

- **README.md** (this file) - Quick start guide
- **docs/EXERCISE_LIBRARY_ARCHITECTURE.md** - Complete implementation details
- **docs/google-docs-setup.md** - Google Docs API configuration
- **docs/architecture-decisions.md** - Design rationale (why one JSON per protocol)
- **docs/structured-instructions-ai.md** - AI voice coaching guide

## Troubleshooting

### Google API Authentication
If you see `credentials not found`:
1. Follow setup in `docs/google-docs-setup.md`
2. Run `uv run python scripts/fetch_from_google.py --auth`
3. Complete OAuth flow in browser

### Validate JSON Output
```bash
for file in output/protocols/*.json; do
    python -m json.tool "$file" > /dev/null && echo "OK $file" || echo "FAIL $file"
done
```

### Verify Exercise IDs Are Unique
```bash
# Should return empty (no duplicates)
jq -r '.exercises[].exerciseID' output/protocols/*.json | sort | uniq -d
```
