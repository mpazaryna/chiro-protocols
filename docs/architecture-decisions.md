# Architecture Decision: One JSON File Per Protocol

## Decision

Generate **one JSON file per protocol** instead of one massive combined file.

## Structure

```
output/
├── protocols/                              # Individual protocol files
│   ├── ref8-rehab-neck-pain.json          (15 exercises, 20KB)
│   ├── ref13-rehab-ankle-sprain.json      (12 exercises, 18KB)
│   ├── ref31-rehab-vestibular-balance.json (20 exercises, 31KB)
│   └── ... (14 total files)
├── library_index.json                      # Metadata (< 1KB)
└── exercise_library_merged.json            # Optional: all combined (500KB)
```

## Benefits

### 1. Testing Isolation ✅

**One file per protocol:**
```bash
# Test ref8 independently
python3 test_protocol.py output/protocols/ref8-rehab-neck-pain.json

# Test passes/fails without affecting other protocols
```

**Massive single file:**
```bash
# One bad parse in ref13 breaks entire library
# Can't isolate which protocol has the issue
# Must fix everything before anything works
```

### 2. Git-Friendly ✅

**One file per protocol:**
```bash
# John updates ref8 neck pain protocol
uv run python scripts/convert.py source/ref8-rehab-neck-pain.txt

# Git diff shows:
modified: output/protocols/ref8-rehab-neck-pain.json  (readable diff)
modified: output/library_index.json                   (exercise count change)

# Other 13 protocols unchanged
```

**Massive single file:**
```bash
# John updates ref8
# Git diff shows: 500KB file changed
# Impossible to see what actually changed
# Merge conflicts in one giant JSON file
```

### 3. Lazy Loading ✅

**SwiftData seeding with individual files:**
```swift
// Load only vestibular exercises when needed
func loadVestibularProtocol() {
    guard let url = Bundle.main.url(forResource: "ref31-rehab-vestibular-balance",
                                      withExtension: "json",
                                      subdirectory: "ExerciseLibrary/protocols") else { return }

    let data = try Data(contentsOf: url)  // 31KB load
    let protocol = try JSONDecoder().decode(ProtocolJSON.self, from: data)
    // Seed only 20 vestibular exercises
}
```

**Massive single file:**
```swift
// Must load all 500KB even if you only need vestibular exercises
let url = Bundle.main.url(forResource: "exercise_library", withExtension: "json")
let data = try Data(contentsOf: url)  // 500KB load
let library = try JSONDecoder().decode(LibraryJSON.self, from: data)
// Parse 200+ exercises to get the 20 you need
```

### 4. Incremental Updates ✅

**One file per protocol:**
```bash
# John updates ref8, ref13, ref42
# Regenerate only those 3:
uv run python scripts/convert.py source/ref8-rehab-neck-pain.txt
uv run python scripts/convert.py source/ref13-rehab-ankle-sprain.txt
uv run python scripts/convert.py source/ref42-rehab-lumbar-disc.txt

# Other 11 protocols untouched
```

**Massive single file:**
```bash
# John updates ref8
# Must regenerate entire 500KB file
# All 14 protocols regenerated even if unchanged
```

### 5. Parallel Processing ✅

**One file per protocol:**
```bash
# Process 14 protocols concurrently
for file in source/*.txt; do
    uv run python scripts/convert.py "$file" &
done
wait

# All 14 protocols processed in parallel
```

**Massive single file:**
```bash
# Must process sequentially to build one file
# 14 protocols × 2 seconds each = 28 seconds
```

### 6. Debugging ✅

**One file per protocol:**
```bash
# Error: "ref13-rehab-ankle-sprain.json failed validation"
# Look at ONLY that file (18KB)
# Find the issue quickly

cat output/protocols/ref13-rehab-ankle-sprain.json | python3 -m json.tool
```

**Massive single file:**
```bash
# Error: "exercise_library.json failed validation"
# Which of 14 protocols has the issue?
# Search through 500KB file to find problem
```

### 7. Versioning ✅

**One file per protocol:**
```json
// Each protocol has its own version
{
  "protocol_ref": "ref8",
  "protocol_name": "Cervical / Neck Pain Rehabilitation",
  "version": "1.0.0",
  "last_updated": "2025-10-21T11:12:45.034411",
  "exercises": [...]
}
```

**Massive single file:**
```json
// One version for everything
// Can't track which protocols were updated
{
  "version": "1.0.0",  // What changed in this version?
  "exercises": [...]   // All 200+ exercises
}
```

### 8. Exercise IDs ✅

**One file per protocol:**
```json
{
  "exerciseID": "ref8_ex001",  // Clearly from ref8
  "exerciseID": "ref13_ex001", // Clearly from ref13
  "exerciseID": "ref31_ex001"  // Clearly from ref31
}
```

No ID collisions. Each protocol owns its ID namespace.

**Massive single file:**
```json
{
  "exerciseID": "exercise_001",  // Which protocol is this from?
  "exerciseID": "exercise_021",  // No way to tell without searching
}
```

## When to Use Merged File

**Merged file is useful for:**
- ✅ Testing full library at once
- ✅ Exporting all exercises to external system
- ✅ Generating comprehensive reports
- ✅ Simpler app integration (if lazy loading not needed)

**Generate merged file when needed:**
```bash
uv run python scripts/convert.py --all --merge
```

## Storage Cost

**14 protocols:**
- Individual files: 14 × ~25KB = 350KB
- Index file: < 1KB
- Merged file (optional): ~500KB
- **Total: 351KB without merge, 851KB with merge**

**Negligible in modern systems.**

## Implementation

**Current behavior:**
```bash
# Default: Individual files + index
uv run python scripts/convert.py --all
→ Creates output/protocols/*.json
→ Creates output/library_index.json

# Optional: Also create merged
uv run python scripts/convert.py --all --merge
→ Additionally creates output/exercise_library_merged.json
```

## Recommendation

**Always use individual files as primary format.**

Benefits far outweigh the minimal storage overhead:
- Better testing
- Better git diffs
- Better performance
- Better debugging
- Better versioning

**Create merged file only when specifically needed.**

## Future: SwiftData Integration

**Lazy loading approach:**
```swift
actor ExerciseLibrarySeeder {
    // Seed one protocol at a time
    func seedProtocol(_ protocolRef: String) async throws {
        let filename = "\(protocolRef)-rehab-*.json"  // e.g., "ref8-rehab-neck-pain.json"
        // Load only this protocol
        // Seed exercises
    }

    // Or seed all protocols
    func seedAllProtocols() async throws {
        let index = try loadIndex()  // Read library_index.json
        for protocol in index.protocols {
            try await seedProtocol(protocol.protocol_ref)
        }
    }
}
```

**Enables:**
- Load protocols on-demand
- Update one protocol without touching others
- Background protocol updates
- Selective protocol seeding based on specialty
