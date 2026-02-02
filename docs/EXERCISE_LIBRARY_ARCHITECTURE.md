# Exercise Library - Actual Implementation (Oct 2025)

## Overview
JSON-based exercise library processing John's rehabilitation protocols from Google Docs into structured, AI-ready format for the chiropractic SOAP note application.

**Current Status**: ✅ Production-ready
- **24 protocols** processed
- **649 exercises** with UUID identifiers
- **Structured step-by-step instructions** for AI voice coaching
- **Google Docs API integration** for automatic fetching
- **One JSON file per protocol** architecture

## What We Actually Built

### Architecture Decisions

#### 1. Storage: One JSON Per Protocol
**Decision**: Individual JSON files instead of one massive file

**Rationale**:
- **Testing Isolation**: Can test individual protocols without loading all 649 exercises
- **Git-Friendly**: Clean diffs when protocols are updated
- **Lazy Loading**: App can load protocols on-demand
- **Incremental Updates**: Update one protocol without regenerating entire library
- **Parallel Processing**: Can process multiple protocols concurrently

**Structure**:
```
output/
├── protocols/                    # Individual protocol files
│   ├── SOAPB_Ref8_Rehab_NeckPain.json
│   ├── SOAPB_Ref13_Rehab_AnkleSprain.json
│   └── ... (24 total)
├── library_index.json            # Metadata index
└── exercise_library_merged.json  # Optional: all protocols combined
```

#### 2. Exercise IDs: UUID-Based
**Decision**: Use UUID v4 for globally unique identifiers

**Example**:
```json
"exerciseID": "da453b4d-b64e-49af-a926-320ae7fedae7"
```

**Rationale**:
- **Zero Collisions**: Guaranteed unique across 649 exercises
- **Protocol-Independent**: IDs don't break if protocol metadata changes
- **Future-Proof**: Can add exercises without checking existing IDs
- **Database-Ready**: Compatible with SwiftData UUID fields

**Rejected Approach**: Protocol-prefixed IDs like "ref13_ex007" caused collisions when ref numbers couldn't be parsed.

#### 3. Structured Instructions for AI Voice Coaching
**Decision**: Store instructions as step objects instead of string arrays

**Format**:
```json
"instructions": [
  {
    "step": 1,
    "instruction": "Sit comfortably with leg extended, foot off the ground"
  },
  {
    "step": 2,
    "instruction": "Use your big toe to trace large letters A through Z in the air"
  },
  {
    "step": 3,
    "instruction": "Move only the ankle, keeping the leg still"
  }
]
```

**Benefits**:
- **AI Voice Coaching**: Enables "Step 2 of 5" announcements
- **Progress Tracking**: Can mark steps as completed
- **Siri Shortcuts**: "Read next step" commands
- **Watch Integration**: Haptic feedback per step
- **Video Sync**: Can timestamp each step to video markers

See: `docs/structured-instructions-ai.md` for complete AI integration guide

#### 4. Source Traceability
Every exercise includes links back to John's Google Docs:

```json
"sourceFile": "SOAPB_Ref13_Rehab_AnkleSprain.txt",
"sourceProtocol": "Ankle Sprain / Instability Rehabilitation"
```

**Benefits**:
- **Audit Trail**: Can verify against original clinical content
- **Quality Assurance**: Trace errors back to source
- **Update Workflow**: Know which exercises need updating when John edits docs
- **Clinical Review**: John can review generated JSON against his source

## File Formats

### Protocol JSON Structure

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
      "purpose": "Promote active range of motion through all planes without load",
      "instructions": [
        {
          "step": 1,
          "instruction": "Sit comfortably with leg extended..."
        }
      ],
      "positions": ["Seated", "Supine"],
      "bodyRegions": ["Ankle"],
      "equipment": ["None"],
      "dosage": {
        "sets": "1-2 rounds",
        "reps": "Complete alphabet",
        "frequency": "2-3x/day",
        "hold": null,
        "duration": "1-2 minutes per set"
      },
      "cuesToAvoid": [
        "Moving entire leg instead of ankle",
        "Rushing through letters"
      ],
      "difficulty": 1,
      "loadLevel": "Non-Weight Bearing",
      "sourceFile": "SOAPB_Ref13_Rehab_AnkleSprain.txt",
      "sourceProtocol": "Ankle Sprain / Instability Rehabilitation",
      "phases": [
        {
          "phaseNumber": 1,
          "phaseName": "Acute Phase (Days 0–10)",
          "goal": "Control swelling, restore gentle motion..."
        }
      ]
    }
  ]
}
```

### Library Index Structure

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

## Workflow

### Option A: Automatic Fetching (Recommended)

**One-time setup**:
1. Complete Google Cloud setup (see `docs/google-docs-setup.md`)
2. Create `protocols.json` with Google Doc IDs
3. Authenticate once: `uv run python scripts/fetch_from_google.py --auth`

**Every time John updates protocols**:
```bash
cd johndocs

# Fetch latest from Google Docs (updates source/*.txt files)
uv run python scripts/fetch_from_google.py --all

# Convert to JSON
uv run python scripts/convert.py --all
```

**Benefits**:
- ✅ Always get latest version
- ✅ No manual downloads
- ✅ Consistent naming
- ✅ Updates 24 protocols in seconds

### Option B: Manual Download

**When John shares new protocol**:
```bash
# Copy to source directory
cp ~/Downloads/NewProtocol.txt source/SOAPB_RefXX_Rehab_Description.txt

# Convert to JSON
uv run python scripts/convert.py --all
```

**Naming Convention**: Keep EXACT name from Google Drive (e.g., `SOAPB_Ref13_Rehab_AnkleSprain.txt`)

## Scripts

### convert.py
Main conversion script that parses .txt protocols into structured JSON.

**Features**:
- Extracts exercises with all metadata
- Generates UUID-based exercise IDs
- Creates structured step-by-step instructions
- Categorizes by body region, position, equipment
- Estimates difficulty and load level
- Links exercises to protocol phases
- Handles both legacy and structured instruction formats

**Usage**:
```bash
# Process all protocols
uv run python scripts/convert.py --all

# Process single protocol
uv run python scripts/convert.py source/SOAPB_Ref13_Rehab_AnkleSprain.txt

# Also create merged file (all protocols combined)
uv run python scripts/convert.py --all --merge
```

**Output**:
- Individual files: `output/protocols/*.json`
- Index: `output/library_index.json`
- Merged (optional): `output/exercise_library_merged.json`

### fetch_from_google.py
Google Docs API client for automatic protocol fetching.

**Features**:
- OAuth2 authentication with secure credential storage
- Batch fetching of multiple protocols
- Auto-naming from document titles
- Plain text extraction
- Error handling and retry logic

**Usage**:
```bash
# First time: authenticate
uv run python scripts/fetch_from_google.py --auth

# Fetch all protocols from protocols.json
uv run python scripts/fetch_from_google.py --all

# Fetch specific protocol
uv run python scripts/fetch_from_google.py --doc-id YOUR_DOC_ID
```

**Setup**: See `docs/google-docs-setup.md` for complete configuration guide.

## Current Data

### Statistics
- **Total Protocols**: 24
- **Total Exercises**: 649
- **Avg Exercises per Protocol**: 27
- **Protocol Phases**: 3-6 phases per protocol
- **Categories**: ROM, Strengthening, Balance, Stretching, Plyometric, Functional, Stability, Neuromotor
- **Body Regions**: Neck, Shoulder, Elbow, Wrist, Thoracic, Lumbar, Hip, Knee, Ankle, Core

### Protocol List
1. Cervical / Neck Pain (Ref 8) - 33 exercises, 6 phases
2. Whiplash / Cervical Acceleration–Deceleration (Ref 9) - 18 exercises, 3 phases
3. Low Back Pain / Lumbar Strain–Sprain (Ref 10) - 25 exercises, 4 phases
4. Sacroiliac Joint Dysfunction (Ref 11) - 25 exercises, 4 phases
5. Shoulder Pain / Rotator Cuff (Ref 12) - 35 exercises, 4 phases
6. Ankle Sprain / Instability (Ref 13) - 32 exercises, 4 phases
7. Hip Pain / Gluteal Weakness (Ref 14) - 26 exercises, 4 phases
8. Knee Pain / Patellofemoral (Ref 15) - 33 exercises, 4 phases
9. Wrist & Elbow Pain (Ref 16) - 33 exercises, 5 phases
10. Thoracic Spine / Upper Back Pain (Ref 17) - 25 exercises, 4 phases
11. Post-Surgical Shoulder (Ref 19) - 32 exercises, 5 phases
12. Lumbar Disc / Core Stabilization (Ref 20) - 28 exercises, 4 phases
13. Cervicogenic Headache (Ref 21) - 23 exercises, 4 phases
14. TMJ Dysfunction (Ref 22) - 23 exercises, 4 phases
15. Thoracic Outlet Syndrome (Ref 23) - 26 exercises, 4 phases
16. Hip Flexor / Iliopsoas Strain (Ref 24) - 28 exercises, 4 phases
17. Rib Pain / Intercostal Strain (Ref 25) - 25 exercises, 4 phases
18. Carpal Tunnel Syndrome (Ref 26) - 27 exercises, 4 phases
19. Scoliosis / Postural Control (Ref 27) - 27 exercises, 4 phases
20. Lateral & Medial Epicondylitis (Ref 28) - 28 exercises, 4 phases
21. Thoracic Hyperkyphosis (Ref 29) - 26 exercises, 4 phases
22. Piriformis Syndrome (Ref 30) - 27 exercises, 4 phases
23. Vestibular / Balance (Ref 31) - 20 exercises, 4 phases
24. Core Endurance / Functional Return (Ref 32) - 24 exercises, 4 phases

## AI Integration

### Structured Instructions Enable

1. **Voice Coaching**
```swift
// SwiftUI voice coaching implementation
class ExerciseCoach: ObservableObject {
    func speakStep(_ stepNumber: Int) {
        guard let step = exercise.instructions.first(where: { $0.step == stepNumber }) else {
            return
        }
        let utterance = AVSpeechUtterance(string: """
        Step \(step.step) of \(exercise.instructions.count).
        \(step.instruction)
        """)
        synthesizer.speak(utterance)
    }
}
```

2. **Apple Intelligence Integration**
- Parse dosage parameters for smart reminders
- Extract body regions for visual overlays
- Identify equipment needs for pre-workout checks
- Analyze difficulty progression across phases

3. **Future Enhancements**
- Video timestamp sync (step numbers → video markers)
- Biometric feedback (heart rate zones per step)
- Form analysis with Vision framework
- Compliance tracking with step completion

See: `docs/structured-instructions-ai.md` for complete guide

## Integration with PAB App

### Current Status
**NOT YET INTEGRATED** - Exercise library exists as standalone data

### Planned Integration: Reference Library UI

The exercise library will be integrated as a **Reference Library card** (similar to existing reference cards like Dermatomes, Myotomes, ROM, Orthopedic Tests).

**Design Principles**:
1. **First-class UI** for accessing exercise data
2. **Browse by condition** (Ankle Sprain, Low Back Pain, etc.)
3. **Browse by phase** (Acute, Subacute, Functional, etc.)
4. **Browse by category** (ROM, Strengthening, Balance, etc.)
5. **Exercise detail view** with voice coaching controls
6. **Patient handout generation**

**Clinical Workflow** (future):
- Exercise prescription happens **AFTER** exam and SOAP note generation
- Connection to clinical intelligence will be added later
- For now: standalone reference tool for accessing John's protocols

### SwiftData Models (Future)

When ready to integrate, create these models:

```swift
@Model
class ExerciseLibraryItem {
    var exerciseID: UUID          // Maps to JSON exerciseID
    var name: String
    var category: String
    var instructions: [InstructionStep]
    var dosage: ExerciseDosage
    var bodyRegions: [String]
    var phases: [ExercisePhase]
    // ... other fields from JSON
}

struct InstructionStep: Codable {
    let step: Int
    let instruction: String
}

struct ExerciseDosage: Codable {
    let sets: String?
    let reps: String?
    let frequency: String?
    let hold: String?
    let duration: String?
}
```

**Migration Strategy**:
1. Load JSON files from app bundle
2. Parse into SwiftData models on first launch
3. Enable search, filtering, favorites
4. Add patient assignment tracking later

## Quality Assurance

### Data Validation
Every protocol conversion is validated for:
- ✅ Valid JSON syntax
- ✅ All required fields present
- ✅ Unique exercise IDs (verified: 649 unique IDs)
- ✅ Structured instructions format
- ✅ Phase relationships intact
- ✅ Source traceability fields

### Testing Workflow
```bash
# Validate all protocols
cd johndocs
for file in output/protocols/*.json; do
    python -m json.tool "$file" > /dev/null && echo "✅ $file" || echo "❌ $file"
done

# Check for duplicate exercise IDs
jq -r '.exercises[].exerciseID' output/protocols/*.json | sort | uniq -d
# (Should return empty - no duplicates)

# Verify exercise count
jq -r '.exercises | length' output/protocols/*.json | paste -sd+ | bc
# (Should return 649)
```

## Documentation Files

### Core Documentation
- **This file**: Architecture overview and implementation details
- `docs/google-docs-setup.md`: Google Docs API setup guide
- `docs/structured-instructions-ai.md`: AI voice coaching integration
- `docs/architecture-decisions.md`: Why one JSON per protocol
- `README.md`: Quick start guide for John and developers

### Script Documentation
- `scripts/convert.py`: Inline comments for parsing logic
- `scripts/fetch_from_google.py`: Inline comments for API integration

### Example Files
- `protocols.example.json`: Template for Google Doc ID mapping
- `output/library_index.json`: Generated metadata index
- `output/protocols/SOAPB_Ref13_Rehab_AnkleSprain.json`: Example protocol

## Git Workflow

### Tracked Files
```
johndocs/
├── source/              # ✅ Tracked - John's source protocols
├── scripts/             # ✅ Tracked - Conversion scripts
├── output/              # ✅ Tracked - Generated JSON files
│   ├── protocols/       # ✅ Tracked - Individual protocol files
│   └── library_index.json  # ✅ Tracked - Metadata index
├── docs/                # ✅ Tracked - Documentation
└── pyproject.toml       # ✅ Tracked - Python dependencies
```

### Ignored Files (Security)
```
credentials/             # ❌ Never commit - Google API credentials
protocols.json           # ❌ Never commit - Contains Google Doc IDs
__pycache__/             # ❌ Never commit - Python cache
.venv/                   # ❌ Never commit - Virtual environment
```

### Commit Messages
```bash
# After updating protocols
git add source/ output/
git commit -m "Update [Protocol Name] from John's Google Doc"

# After adding new protocol
git add source/SOAPB_RefXX_*.txt output/protocols/SOAPB_RefXX_*.json output/library_index.json
git commit -m "Add [Protocol Name] to exercise library (XX exercises)"

# After script improvements
git add scripts/
git commit -m "Improve exercise extraction for [specific improvement]"
```

## Troubleshooting

### Issue: Duplicate Exercise IDs
**Symptom**: Multiple exercises share same ID
**Cause**: Old protocol-prefix approach
**Fix**: ✅ Already fixed - using UUIDs now

### Issue: Google API Authentication Fails
**Symptom**: `credentials not found` error
**Solution**: See `docs/google-docs-setup.md` - complete OAuth setup

### Issue: JSON Parsing Errors
**Symptom**: `json.tool` validation fails
**Solution**: Run `uv run python scripts/convert.py --all` to regenerate

### Issue: Instructions Not Structured
**Symptom**: Instructions are string arrays instead of step objects
**Solution**: ✅ Already handled - convert.py supports both legacy and structured formats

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
- [ ] Exercise versioning (track changes over time)
- [ ] Analytics (most prescribed exercises)
- [ ] ML-powered exercise recommendations

## Related Issues
- Issue #60: Exam Visualization (separate concern)
- Issue #64: Clinical Intelligence Templates (completed - JSON output)
- Issue #49: MLX + SOAP Generation Integration (in progress)

## Success Metrics
- ✅ 24 protocols converted to JSON
- ✅ 649 exercises with unique UUIDs
- ✅ Zero duplicate exercise IDs
- ✅ Structured instructions for AI coaching
- ✅ Google Docs API integration working
- ✅ One JSON per protocol architecture
- ✅ Complete source traceability
- ⏳ SwiftData integration (pending)
- ⏳ Reference Library UI (pending)

## Notes
- **Single Source of Truth**: John's Google Docs - never edit exercises in JSON directly
- **HIPAA Compliance**: All processing happens locally, no PHI in exercise library
- **On-Device AI**: Structured format optimized for Apple Intelligence integration
- **Clinical Review**: John reviews generated JSON against source before deployment
