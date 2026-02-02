# Exercise Library Modularization - Implementation Guide

> **⚠️ NOTE: This document described a THEORETICAL architecture.**
>
> **✅ ACTUAL IMPLEMENTATION:** See `docs/EXERCISE_LIBRARY_ARCHITECTURE.md` for what was actually built.
>
> This file is kept for historical reference but does NOT reflect the current implementation.

---

## Overview
Refactor the current monolithic rehabilitation protocol system into a modular, reusable exercise library with a base class architecture for the chiropractic SOAP note application.

## Current State
- Rehabilitation protocols stored as single large documents (e.g., SOAPB_Ref13_Rehab_AnkleSprain.txt)
- Exercises embedded within protocol phases
- No reusability between protocols
- Difficult to maintain and update individual exercises
- CPT codes mixed with reference materials

## Proposed Architecture

### Core Components

#### 1. BaseExercise Model
A SwiftData model representing individual exercises with full metadata:

```swift
@Model
class BaseExercise {
    // Identity
    var exerciseID: String          // Unique identifier: "ankle_alphabet_001"
    var name: String                // Display name
    var category: String            // "ROM", "Strengthening", "Balance", "Plyometric"
    
    // Instructions
    var purpose: String             // Clinical purpose
    var instructions: [String]      // Step-by-step guide
    var cuesToAvoid: [String]?      // Common mistakes
    
    // Dosage Parameters (Optional for flexibility)
    var defaultSets: String?        // "2", "2-3"
    var defaultReps: String?        // "15", "10-15", "1-2 rounds"
    var defaultHold: String?        // "5 seconds", "15-20 seconds"
    var defaultFrequency: String?   // "2-3x/day", "daily"
    var defaultDuration: String?    // "1-2 minutes"
    
    // Categorization
    var bodyRegions: [String]       // ["Ankle", "Foot"]
    var positions: [String]         // ["Seated", "Supine", "Standing"]
    var equipmentNeeded: [String]   // ["None", "Theraband", "Wall"]
    var movementPlanes: [String]    // ["Sagittal", "Frontal", "Transverse"]
    
    // Clinical Parameters
    var difficulty: Int             // 1-5 scale
    var loadLevel: String           // "Non-Weight Bearing", "Partial WB", "Full WB"
    var contraindicationFlags: [String] // ["Acute Fracture", "DVT"]
    
    // Relationships
    var progressionIDs: [String]?   // Links to harder versions
    var regressionIDs: [String]?    // Links to easier versions
    var variationIDs: [String]?     // Alternative exercises
    
    // Media
    var imageURLs: [String]?
    var videoURL: String?
}
```

#### 2. ProtocolPhaseTemplate Model
Represents a phase within a rehabilitation protocol:

```swift
@Model 
class ProtocolPhaseTemplate {
    var templateID: String
    var name: String               // "Acute Phase"
    var condition: String          // "Ankle Sprain"
    var phaseNumber: Int
    var dayRangeStart: Int
    var dayRangeEnd: Int?
    var goal: String
    var exerciseConfigs: [ExerciseConfig]
}
```

#### 3. ExerciseConfig Structure
Links exercises to protocols with phase-specific modifications:

```swift
struct ExerciseConfig: Codable {
    let exerciseID: String
    let orderNumber: Int
    var customSets: String?
    var customReps: String?
    var customFrequency: String?
    var customInstructions: String?
    var progressionCriteria: String?
}
```

#### 4. PatientExerciseAssignment Model
Tracks patient-specific exercise prescriptions:

```swift
@Model
class PatientExerciseAssignment {
    var patientID: String
    var exerciseID: String
    var dateAssigned: Date
    var customParameters: ExerciseConfig?
    var status: String              // "Active", "Completed", "Modified"
    var patientFeedback: String?
    var providerNotes: String?
}
```

## File Structure

```
/ExerciseLibrary
├── /ROM
│   ├── ankle_alphabet.json
│   ├── ankle_circles.json
│   ├── ankle_pumps.json
│   └── calf_stretch_gentle.json
├── /Strengthening
│   ├── /Ankle
│   │   ├── heel_raises_bilateral.json
│   │   ├── heel_raises_single.json
│   │   ├── theraband_dorsiflexion.json
│   │   ├── theraband_plantarflexion.json
│   │   ├── theraband_inversion.json
│   │   └── theraband_eversion.json
│   ├── /Hip
│   │   ├── clamshells.json
│   │   └── bridges.json
│   └── /Core
│       └── dead_bugs.json
├── /Balance
│   ├── single_leg_stance.json
│   ├── tandem_stance.json
│   ├── balance_pad_training.json
│   └── baps_board_circles.json
├── /Plyometric
│   ├── lateral_hops.json
│   ├── forward_backward_hops.json
│   └── jump_rope.json
└── /Functional
    ├── step_ups.json
    ├── heel_toe_walking.json
    └── figure_8_jog.json

/ProtocolTemplates
├── /Ankle
│   ├── ankle_sprain_lateral.json
│   ├── ankle_sprain_medial.json
│   └── achilles_tendinopathy.json
├── /Knee
│   ├── acl_rehab.json
│   └── patellofemoral_pain.json
└── /Shoulder
    └── rotator_cuff_repair.json
```

## Implementation Tasks

### Phase 1: Data Model Creation
1. Create BaseExercise SwiftData model
2. Create ProtocolPhaseTemplate model
3. Create ExerciseConfig structure
4. Create PatientExerciseAssignment model
5. Set up SwiftData container and migration

### Phase 2: Exercise Library Population
1. Parse existing protocol files (starting with SOAPB_Ref13)
2. Extract individual exercises
3. Create JSON files for each exercise
4. Assign unique exercise IDs
5. Categorize by body region, type, and difficulty

### Phase 3: Protocol Template Creation
1. Convert existing protocols to new template format
2. Create ExerciseConfig entries linking exercises to phases
3. Maintain phase progression logic
4. Preserve clinical notes and contraindications

### Phase 4: Data Access Layer
1. Create ExerciseLibraryManager class
2. Implement exercise search/filter functionality
3. Build protocol assembly from templates
4. Add patient assignment tracking

### Phase 5: Clinical Intelligence Integration
1. Create patient handout generator
2. Build exercise progression recommender
3. Implement compliance tracking
4. Add outcome measurement integration

### Phase 6: UI Integration
1. Update exercise prescription interface
2. Create exercise browser/search view
3. Build patient education export
4. Add progress tracking visualizations

## Migration Strategy

### Step 1: Parallel Implementation
- Keep existing protocol files intact
- Build new system alongside current implementation
- No disruption to current functionality

### Step 2: Data Migration
- Parse all existing protocol files
- Create exercise library entries
- Generate protocol templates
- Validate data integrity

### Step 3: Testing
- Compare output between old and new systems
- Verify all exercises properly categorized
- Test patient assignment workflow
- Validate CPT code separation

### Step 4: Cutover
- Switch to new system for new prescriptions
- Migrate existing patient assignments
- Archive old protocol files
- Update documentation

## Benefits

### Immediate Benefits
- **Reusability**: Same exercise used across multiple protocols
- **Maintainability**: Update exercise once, reflected everywhere
- **Searchability**: Find exercises by any parameter
- **Flexibility**: Build custom protocols on demand

### Long-term Benefits
- **Scalability**: Easy to add new exercises and protocols
- **Version Control**: Track changes to individual exercises
- **Analytics**: Track which exercises are most prescribed/effective
- **Integration**: Easy to add AI-powered recommendations

## Technical Considerations

### Performance
- Lazy loading of exercise details
- Indexed search on common fields
- Cached protocol assemblies
- Background sync for updates

### Data Integrity
- Unique exercise IDs prevent duplicates
- Validate all required fields
- Maintain referential integrity
- Audit trail for modifications

### Security
- Separate patient data from reference data
- Encrypt patient assignment records
- Role-based access to protocol modifications
- HIPAA compliance maintained

## Example JSON Files

### Exercise: ankle_alphabet.json
```json
{
  "exerciseID": "ankle_alphabet_001",
  "name": "Ankle Alphabet",
  "category": "ROM",
  "purpose": "Promote active range of motion without load",
  "instructions": [
    "Sit comfortably with leg extended",
    "Lift foot slightly off surface",
    "Use big toe to trace letters A through Z",
    "Make letters as large as comfortable without pain",
    "Rest if fatigued, then continue"
  ],
  "cuesToAvoid": [
    "Moving entire leg instead of just ankle",
    "Rushing through letters",
    "Pushing through pain"
  ],
  "defaultSets": "1-2",
  "defaultReps": "complete alphabet",
  "defaultFrequency": "2-3x/day",
  "bodyRegions": ["Ankle", "Foot"],
  "positions": ["Seated", "Supine"],
  "equipmentNeeded": [],
  "movementPlanes": ["Sagittal", "Frontal", "Transverse"],
  "difficulty": 1,
  "loadLevel": "Non-Weight Bearing",
  "contraindicationFlags": ["Acute Fracture", "Complete Rupture"],
  "progressionIDs": ["ankle_circles_002"],
  "variationIDs": ["ankle_numbers_001a"]
}
```

### Protocol Template: ankle_sprain_phase1.json
```json
{
  "templateID": "ankle_sprain_acute_001",
  "name": "Ankle Sprain - Acute Phase",
  "condition": "Lateral Ankle Sprain",
  "phaseNumber": 1,
  "dayRangeStart": 0,
  "dayRangeEnd": 10,
  "goal": "Control swelling, restore gentle motion, maintain circulation without stressing ligaments",
  "exerciseConfigs": [
    {
      "exerciseID": "ankle_alphabet_001",
      "orderNumber": 1,
      "customFrequency": "2-3x/day",
      "progressionCriteria": "Complete without pain"
    },
    {
      "exerciseID": "ankle_circles_002",
      "orderNumber": 2,
      "customSets": "2",
      "customReps": "10 each direction",
      "progressionCriteria": "Full circles without restriction"
    },
    {
      "exerciseID": "toe_curls_003",
      "orderNumber": 3,
      "customSets": "2",
      "customReps": "15",
      "customFrequency": "1-2x/day"
    }
  ]
}
```

## API Design

### ExerciseLibraryManager

```swift
class ExerciseLibraryManager {
    // Search and Filter
    func searchExercises(query: String) -> [BaseExercise]
    func filterByBodyRegion(_ region: String) -> [BaseExercise]
    func filterByCategory(_ category: String) -> [BaseExercise]
    func filterByDifficulty(max: Int) -> [BaseExercise]
    func filterByEquipment(_ equipment: [String]) -> [BaseExercise]
    
    // Protocol Management
    func loadProtocolTemplate(_ templateID: String) -> ProtocolPhaseTemplate?
    func assembleProtocol(from templates: [ProtocolPhaseTemplate]) -> RehabProtocol
    func createCustomProtocol(exercises: [String], phase: String) -> ProtocolPhaseTemplate
    
    // Patient Assignment
    func assignExerciseToPatient(_ exerciseID: String, patientID: String, customConfig: ExerciseConfig?)
    func getPatientExercises(_ patientID: String, activeOnly: Bool) -> [PatientExerciseAssignment]
    func updateExerciseStatus(_ assignmentID: String, status: String)
    
    // Export and Reporting
    func generatePatientHandout(_ assignments: [PatientExerciseAssignment]) -> String
    func exportToJSON(_ protocol: RehabProtocol) -> Data
    func generateComplianceReport(_ patientID: String, dateRange: DateRange) -> ComplianceReport
}
```

## Testing Strategy

### Unit Tests
- Exercise CRUD operations
- Protocol assembly logic
- Search and filter functions
- Data validation

### Integration Tests
- SwiftData persistence
- JSON parsing/serialization
- Migration from old format
- CPT code separation

### UI Tests
- Exercise prescription workflow
- Patient handout generation
- Progress tracking updates
- Search functionality

## Success Metrics
- Zero data loss during migration
- 50% reduction in time to create custom protocols
- 100% of exercises properly categorized
- Complete separation of CPT codes from reference data
- Improved exercise prescription workflow efficiency

## Dependencies
- SwiftData framework
- JSON parsing libraries
- Existing SOAP note infrastructure
- MLX integration (for future AI features)

## Timeline Estimate
- Phase 1-2: 1 week (Data models and library population)
- Phase 3-4: 1 week (Templates and data access)
- Phase 5-6: 1 week (Clinical intelligence and UI)
- Testing & Migration: 1 week

Total: ~4 weeks

## Notes
- Maintain backward compatibility during transition
- Consider versioning for exercise modifications
- Plan for future ML/AI exercise recommendation features
- Ensure HIPAA compliance throughout