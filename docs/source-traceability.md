# Source File Traceability

## Overview

Every exercise in `exercise_library_v1.json` includes two fields that trace back to its origin:

```json
{
  "exerciseID": "exercise_021",
  "name": "Chin Tucks (Supine or Seated)",
  "sourceFile": "ref8-rehab-neck-pain.txt",
  "sourceProtocol": "Cervical / Neck Pain Rehabilitation",
  ...
}
```

## Fields

### `sourceFile`
- **Type:** String
- **Example:** `"ref8-rehab-neck-pain.txt"`
- **Purpose:** Exact filename in `source/` directory
- **Use:** Trace back to the original Google Docs export

### `sourceProtocol`
- **Type:** String
- **Example:** `"Cervical / Neck Pain Rehabilitation"`
- **Purpose:** Human-readable protocol name (from `# SOAPB Reference:` header)
- **Use:** Display in UI, group exercises by protocol

## Use Cases

### 1. Clinical Validation

**Scenario:** Doctor questions an exercise instruction

```bash
# Find the exercise
cat output/exercise_library_v1.json | python3 -c "
import sys, json
data = json.load(sys.stdin)
ex = [e for e in data['exercises'] if e['name'] == 'Chin Tucks (Supine or Seated)'][0]
print(f'Source: {ex[\"sourceFile\"]}')
"

# Output: Source: ref8-rehab-neck-pain.txt

# Review original source
cat source/ref8-rehab-neck-pain.txt | grep -A 5 "Chin Tucks"
```

### 2. Bulk Updates

**Scenario:** John updates neck pain protocol with new research

```bash
# 1. Replace source file
cp ~/Downloads/ref8-rehab-neck-pain-updated.txt source/ref8-rehab-neck-pain.txt

# 2. Regenerate library
uv run python scripts/convert.py --all

# 3. See what changed
git diff output/exercise_library_v1.json

# All exercises with sourceFile="ref8-rehab-neck-pain.txt" are updated
# Exercises from ref31 remain unchanged
```

### 3. Exercise Provenance

**Scenario:** Track which protocols contribute which exercises

```bash
# Count exercises by source file
cat output/exercise_library_v1.json | python3 -c "
import sys, json
from collections import Counter
data = json.load(sys.stdin)
sources = Counter(e['sourceFile'] for e in data['exercises'])
for source, count in sources.items():
    print(f'{source}: {count} exercises')
"

# Output:
# ref31-rehab-vestibular-balance.txt: 20 exercises
# ref8-rehab-neck-pain.txt: 15 exercises
```

### 4. Protocol Grouping in UI

**SwiftUI Example:**

```swift
struct ExerciseLibraryView: View {
    @Query var exercises: [BaseExercise]

    var exercisesByProtocol: [String: [BaseExercise]] {
        Dictionary(grouping: exercises, by: { $0.sourceProtocol })
    }

    var body: some View {
        List {
            ForEach(exercisesByProtocol.keys.sorted(), id: \.self) { protocol in
                Section(protocol) {
                    ForEach(exercisesByProtocol[protocol]!) { exercise in
                        ExerciseRow(exercise: exercise)
                    }
                }
            }
        }
    }
}
```

### 5. Incremental Updates

**Scenario:** Only regenerate exercises from one protocol

```bash
# Process single protocol
uv run python scripts/convert.py source/ref8-rehab-neck-pain.txt

# Merge with existing library (future enhancement)
# For now, use --all to regenerate everything
```

### 6. Audit Trail

**Scenario:** Regulatory compliance - prove exercise source

```json
{
  "exerciseID": "exercise_001",
  "name": "Epley Maneuver (Posterior Canal BPPV)",
  "sourceFile": "ref31-rehab-vestibular-balance.txt",
  "sourceProtocol": "Vestibular / Balance / Positional Vertigo Rehabilitation",
  "purpose": "Reposition displaced otoliths from posterior canal."
}
```

**Audit response:**
> "Exercise 001 (Epley Maneuver) was extracted from John's Ref 31 protocol (Vestibular Balance), exported from Google Docs on 2025-10-21. The original source is maintained in our version control at `johndocs/source/ref31-rehab-vestibular-balance.txt`."

## Storage Cost

**Per exercise overhead:**
- `sourceFile`: ~30 bytes (`"ref8-rehab-neck-pain.txt"`)
- `sourceProtocol`: ~45 bytes (`"Cervical / Neck Pain Rehabilitation"`)
- **Total:** ~75 bytes per exercise

**For 1000 exercises:**
- 75,000 bytes = 75 KB
- **Negligible** in modern systems

## Benefits

✅ **Traceability** - Always know where an exercise came from
✅ **Auditability** - Prove clinical source for regulatory compliance
✅ **Maintainability** - Update one protocol, see which exercises change
✅ **Grouping** - Organize exercises by protocol in UI
✅ **Version Control** - Track changes back to source files
✅ **Clinical Safety** - Verify exercise instructions against original source

## Alternative: Without Source Tracking

❌ **Problems without `sourceFile`:**
1. "Where did this exercise come from?" - Unknown
2. John updates ref8 - Which exercises need regeneration? - Unknown
3. Exercise instruction seems wrong - How to verify? - Manual search through all source files
4. Regulatory audit - Where's the source? - "We think it's from one of these 20 protocols..."

## Recommendation

**Always include source tracking fields.**

The storage cost is trivial, but the benefits are significant:
- Clinical safety (verify against source)
- Audit compliance (prove provenance)
- Maintenance efficiency (targeted updates)
- UI organization (group by protocol)

**Cost:** 75 bytes per exercise
**Benefit:** Complete traceability and auditability
