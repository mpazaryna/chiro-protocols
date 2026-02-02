# John's Clinical Protocol Processing

**Purpose:** Convert John's Google Docs rehabilitation protocols into structured JSON for the PAB exercise library.

**Current Status**: ✅ Production-ready
- **24 protocols** processed
- **649 exercises** with UUID identifiers
- **Structured step-by-step instructions** for AI voice coaching
- **Google Docs API integration** for automatic fetching
- **One JSON file per protocol** architecture

📖 **See `docs/EXERCISE_LIBRARY_ARCHITECTURE.md` for complete implementation details**

## Directory Structure

```
johndocs/
├── source/                  # Source .txt files from Google Docs
│   ├── SOAPB_Ref8_Rehab_NeckPain.txt
│   ├── SOAPB_Ref13_Rehab_AnkleSprain.txt
│   └── ... (24 protocols total)
├── scripts/                 # Python processing tools
│   ├── convert.py           # Main conversion script
│   ├── fetch_from_google.py # Google Docs API client
│   └── validate.py          # JSON schema validation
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
- ✅ Always get latest version
- ✅ No manual downloads
- ✅ Consistent naming
- ✅ Updates 14 protocols in seconds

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
cd johndocs
uv run python scripts/convert.py --all
```

This generates:
- Individual JSON files in `output/protocols/`
- Index file: `output/library_index.json`

**Process single protocol:**

```bash
cd johndocs
uv run python scripts/convert.py source/ref8-rehab-neck-pain.txt
```

**Also create merged file** (all protocols combined):

```bash
cd johndocs
uv run python scripts/convert.py --all --merge
```

This additionally creates `output/exercise_library_merged.json`

### 3. Validate Output

Check that JSON is valid and complete:

```bash
uv run python scripts/validate.py output/exercise_library_v1.json
```

### 4. Copy to App

**Copy individual protocol files** (recommended - allows lazy loading):

```bash
mkdir -p ../native/pab/pab/Resources/ExerciseLibrary/protocols
cp output/protocols/*.json ../native/pab/pab/Resources/ExerciseLibrary/protocols/
cp output/library_index.json ../native/pab/pab/Resources/ExerciseLibrary/
```

**Or copy merged file** (simpler, but all-or-nothing loading):

```bash
cp output/exercise_library_merged.json ../native/pab/pab/Resources/ExerciseLibrary/
```

### 5. Commit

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

**Enables**:
- AI voice coaching ("Step 2 of 5...")
- Siri Shortcuts integration
- Progress tracking
- Video timestamp sync

See: `docs/structured-instructions-ai.md` for AI integration guide

### Source Traceability
Every exercise links back to John's original Google Doc:

```json
"sourceFile": "SOAPB_Ref13_Rehab_AnkleSprain.txt",
"sourceProtocol": "Ankle Sprain / Instability Rehabilitation"
```

### One JSON Per Protocol Architecture
Benefits:
- ✅ **Testing Isolation** - Test individual protocols
- ✅ **Git-Friendly** - Clean diffs when protocols update
- ✅ **Lazy Loading** - App loads protocols on-demand
- ✅ **Incremental Updates** - Update one protocol at a time

See: `docs/architecture-decisions.md` for complete rationale

## Philosophy

**Single Source of Truth:** John's Google Docs

- John maintains clinical content (exercises, protocols, dosages)
- Google Docs version history tracks all changes
- This directory processes/formats his content
- **Never edit exercises directly in JSON** - always update source Google Docs
- Every exercise includes `sourceFile` field for traceability back to original protocol

**Separation of Concerns:**

- `mlx/` = Machine learning model training
- `johndocs/` = Clinical content processing
- `native/pab/` = Swift application code

## Integration Status

### Current: Standalone Data
- ✅ 24 protocols converted to JSON
- ✅ 649 exercises with complete metadata
- ✅ Ready for SwiftData integration
- ⏳ **NOT YET INTEGRATED** into PAB app

### Next: Reference Library UI
The exercise library will be integrated as a **Reference Library card** (similar to existing cards like Dermatomes, Myotomes, ROM).

**Design Goals**:
1. First-class UI for accessing exercise data
2. Browse by condition, phase, or category
3. Exercise detail view with voice coaching
4. Patient handout generation
5. Standalone reference tool initially
6. Clinical workflow integration later

See: `docs/EXERCISE_LIBRARY_ARCHITECTURE.md` for integration planning

## Documentation

### Getting Started
- **README.md** (this file) - Quick start guide
- **docs/EXERCISE_LIBRARY_ARCHITECTURE.md** - Complete implementation details

### Setup Guides
- **docs/google-docs-setup.md** - Google Docs API configuration
- **docs/architecture-decisions.md** - Design rationale (why one JSON per protocol)

### AI Integration
- **docs/structured-instructions-ai.md** - AI voice coaching guide

## Troubleshooting

### Google API Authentication
If you see `credentials not found`:
1. Follow setup in `docs/google-docs-setup.md`
2. Run `uv run python scripts/fetch_from_google.py --auth`
3. Complete OAuth flow in browser

### Validate JSON Output
```bash
# Check all protocols are valid JSON
for file in output/protocols/*.json; do
    python -m json.tool "$file" > /dev/null && echo "✅ $file" || echo "❌ $file"
done
```

### Verify Exercise IDs Are Unique
```bash
# Should return empty (no duplicates)
jq -r '.exercises[].exerciseID' output/protocols/*.json | sort | uniq -d
```

## Future Enhancements

### High Priority
- [ ] SwiftData integration in PAB app
- [ ] Reference Library UI card
- [ ] Exercise search and filtering
- [ ] Patient handout generation

### Medium Priority
- [ ] Exercise video links
- [ ] Progression/regression relationships
- [ ] Custom protocol builder
- [ ] Compliance tracking

### Low Priority
- [ ] Multi-language support
- [ ] Exercise versioning
- [ ] Exercise deduplication across protocols
- [ ] ML-powered exercise recommendations

## Related Files
- **Project Docs**: `/Users/mpaz/workspace/chiro/docs/`
- **PAB App**: `/Users/mpaz/workspace/chiro/native/pab/`
- **MLX Training**: `/Users/mpaz/workspace/chiro/mlx/`
