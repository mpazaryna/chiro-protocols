# Refactor: Modularize Exercise Library with BaseExercise Architecture

> **⚠️ NOTE: This was a GITHUB ISSUE TEMPLATE describing proposed work.**
>
> **✅ ACTUAL IMPLEMENTATION:** See `docs/EXERCISE_LIBRARY_ARCHITECTURE.md` for what was actually built.
>
> **📋 NEXT STEPS:** See `docs/REFERENCE_LIBRARY_INTEGRATION.md` for UI integration design.
>
> This file is kept for historical reference but does NOT reflect the current state.

---

## Problem Statement
Currently, rehabilitation protocols are stored as monolithic text files (e.g., `SOAPB_Ref13_Rehab_AnkleSprain.txt`) with exercises embedded directly in the protocol phases. This creates several issues:
- No reusability of exercises across protocols
- Difficult to maintain and update individual exercises
- Cannot build custom protocols dynamically
- CPT codes mixed with reference materials
- No way to track patient-specific modifications

## Proposed Solution
Implement a modular exercise library system using SwiftData with:
- Individual exercise files in JSON format
- BaseExercise model class for exercise management
- Protocol templates that reference exercises by ID
- Smart protocol builder for custom programs
- Complete separation of billing codes from reference data

---

## ✅ What Was Actually Built (Oct 2025)

### Data Processing Complete
- ✅ 24 protocols processed from John's Google Docs
- ✅ 649 exercises with UUID-based IDs
- ✅ Structured step-by-step instructions for AI voice coaching
- ✅ One JSON file per protocol architecture
- ✅ Google Docs API integration for automatic fetching
- ✅ Complete source traceability

### Still Pending
- ⏳ SwiftData integration in PAB app
- ⏳ Reference Library UI implementation
- ⏳ Search and filtering
- ⏳ Voice coaching controls
- ⏳ Patient handout generation
- ⏳ Clinical workflow integration

**See `docs/REFERENCE_LIBRARY_INTEGRATION.md` for complete UI design and implementation plan.**

---

## Original Proposal (For Reference)

## Acceptance Criteria
- [ ] All exercises from existing protocols extracted into individual JSON files
- [ ] BaseExercise SwiftData model implemented with all required fields
- [ ] ProtocolPhaseTemplate model created and tested
- [ ] Exercise library organized by category and body region
- [ ] Existing protocols converted to new template format
- [ ] Patient assignment tracking implemented
- [ ] Search and filter functionality working
- [ ] CPT codes completely separated from exercise data
- [ ] Zero data loss during migration
- [ ] All unit tests passing
- [ ] Documentation updated

## Technical Implementation

### New Models Required
```swift
- BaseExercise (SwiftData model)
- ProtocolPhaseTemplate (SwiftData model)  
- ExerciseConfig (Codable struct)
- PatientExerciseAssignment (SwiftData model)
```

### File Structure
```
/ExerciseLibrary
  /ROM
  /Strengthening
  /Balance
  /Plyometric
  /Functional
/ProtocolTemplates
  /Ankle
  /Knee
  /Shoulder
```

## Tasks Breakdown

### Data Layer
- [ ] Create BaseExercise model with all properties
- [ ] Create ProtocolPhaseTemplate model
- [ ] Create ExerciseConfig structure
- [ ] Create PatientExerciseAssignment model
- [ ] Set up SwiftData migrations

### Exercise Library
- [ ] Parse SOAPB_Ref13 ankle sprain protocol
- [ ] Extract 32 individual exercises
- [ ] Create JSON template structure
- [ ] Generate unique exercise IDs
- [ ] Categorize by type, region, difficulty
- [ ] Add progression/regression relationships

### Protocol Templates  
- [ ] Convert Phase 1 (Acute) to template
- [ ] Convert Phase 2 (Subacute) to template
- [ ] Convert Phase 3 (Functional) to template
- [ ] Convert Phase 4 (Return to Activity) to template
- [ ] Convert Maintenance phase to template
- [ ] Create ExerciseConfig entries for each phase

### Business Logic
- [ ] Implement ExerciseLibraryManager
- [ ] Add search functionality
- [ ] Add filter by body region
- [ ] Add filter by equipment
- [ ] Add filter by difficulty
- [ ] Build protocol assembly logic
- [ ] Create patient assignment methods

### UI Updates
- [ ] Update exercise prescription interface
- [ ] Create exercise browser view
- [ ] Add search/filter UI components
- [ ] Build patient handout generator
- [ ] Add progress tracking view

### Testing
- [ ] Unit tests for all models
- [ ] Integration tests for data persistence
- [ ] Test protocol assembly
- [ ] Test search/filter operations
- [ ] Test migration from old format
- [ ] UI automation tests

### Documentation
- [ ] Update technical documentation
- [ ] Create exercise library guide
- [ ] Document API methods
- [ ] Add inline code documentation

## Benefits
✅ **Reusability** - Use same exercise across multiple protocols
✅ **Maintainability** - Update once, reflect everywhere  
✅ **Scalability** - Easy to add new exercises
✅ **Flexibility** - Build custom protocols on demand
✅ **Tracking** - Monitor patient progress per exercise
✅ **Clean Architecture** - Separation of concerns

## Risks & Mitigation
| Risk | Mitigation |
|------|------------|
| Data loss during migration | Run parallel systems during transition |
| Performance with large dataset | Implement lazy loading and caching |
| Breaking existing functionality | Comprehensive test coverage |
| User adoption | Gradual rollout with training |

## Dependencies
- SwiftData framework
- Existing SOAP note infrastructure  
- Current protocol files for parsing

## Estimated Timeline
- **Week 1**: Data models and exercise extraction
- **Week 2**: Protocol templates and data access layer
- **Week 3**: UI updates and integration
- **Week 4**: Testing and migration

## Definition of Done
- [ ] All existing protocols converted to new format
- [ ] Exercise library fully populated and categorized
- [ ] Search and filter working with <100ms response
- [ ] Patient assignments tracking properly
- [ ] Zero regressions in existing functionality
- [ ] Test coverage >80%
- [ ] Documentation complete
- [ ] Code reviewed and approved
- [ ] Successfully deployed to development environment

## Related Issues
- #___ (CPT Code Separation)
- #___ (Patient Progress Tracking)
- #___ (Clinical Intelligence Reports)

## Labels
`refactor` `enhancement` `data-architecture` `high-priority` `exercise-library`

## Assignees
_To be assigned_

## Milestone
v2.0 - Clinical Intelligence Update

---

### Additional Context
This refactor is critical for the upcoming clinical intelligence features and will enable:
- AI-powered exercise recommendations
- Outcome tracking and analytics  
- Dynamic protocol adjustments
- Integration with progress monitoring

### Files to Reference
- Current: `/SOAPB_Ref13_Rehab_AnkleSprain.txt`
- Implementation Guide: `exercise_library_implementation.md`

### Questions for Discussion
1. Should we version exercises for tracking changes over time?
2. How many exercises do we expect to have total?
3. Should we support video links in phase 1?
4. Do we need multi-language support for exercises?