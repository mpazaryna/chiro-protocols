# Reference Library Integration - Exercise Library UI Design

## Overview
Integrate the exercise library (649 exercises across 24 protocols) into the PAB app's Reference Library as a first-class UI component for accessing rehabilitation protocol data.

**Status**: Design phase - UI implementation pending
**Priority**: High - enables John to access protocols in production app
**Approach**: Standalone reference tool first, clinical workflow integration later

## Context

### Current Reference Library Cards
The PAB app's Reference Library currently includes these cards:
- **Dermatomes** - Nerve distribution patterns
- **Myotomes** - Muscle innervation testing
- **Cervical ROM** - Range of motion normals
- **Lumbar ROM** - Range of motion normals
- **Orthopedic Tests** - Physical exam procedures
- **Neurological Exam** - Neuro assessment protocols
- **Common ICD-10 Codes** - Diagnostic codes
- **Common CPT Codes** - Billing codes

### New Card: Rehabilitation Protocols
Add a new card to this library:
- **Rehabilitation Protocols** - Exercise library with 24 protocols and 649 exercises

## Design Principles

### 1. First-Class UI
**Goal**: This is NOT a secondary feature - it's a primary reference tool

**Design Implications**:
- Equal prominence to existing reference cards
- Fast, fluid navigation (no delays loading 649 exercises)
- Beautiful presentation of exercise data
- Platform-adaptive (macOS and iOS)

### 2. Standalone Reference Tool
**Goal**: Access protocols independently, before connecting to clinical workflow

**What This Means**:
- Browse protocols by condition
- View exercise details
- Generate patient handouts
- Voice coaching controls
- **NOT YET**: AI recommendations from patient data
- **NOT YET**: Auto-prescription from SOAP notes

### 3. Clinical Workflow Integration Later
**Goal**: Once standalone UI is solid, connect to exam/note workflows

**Future Connections**:
- AI-powered exercise recommendation from exam findings
- Auto-populate exercises in SOAP plan
- Patient compliance tracking
- Outcome measurement integration

**User's explicit guidance**:
> "hold off on clinical workflow and first treat this as a first class UI to get to the data details, once that's solid, wiring in a connection between an exam, note or other clinical intelligence will be quite different"

## UI Flow

### Level 1: Reference Library Home
```
┌─────────────────────────────────────┐
│  Reference Library                  │
├─────────────────────────────────────┤
│  ┌───────┐ ┌───────┐ ┌───────┐     │
│  │ Derm- │ │ Myo-  │ │ Cervical│   │
│  │atomes │ │ tomes │ │  ROM   │    │
│  └───────┘ └───────┘ └───────┘     │
│  ┌───────┐ ┌───────┐ ┌───────┐     │
│  │Ortho- │ │Neuro  │ │ ICD-10│     │
│  │pedic  │ │ Exam  │ │ Codes │     │
│  └───────┘ └───────┘ └───────┘     │
│  ┌───────────────────────┐          │
│  │ NEW: Rehabilitation   │  ← Add  │
│  │      Protocols        │   here  │
│  │  24 protocols         │          │
│  │  649 exercises        │          │
│  └───────────────────────┘          │
└─────────────────────────────────────┘
```

**Interaction**: Tap/click "Rehabilitation Protocols" → Navigate to protocol browser

### Level 2: Protocol Browser
```
┌─────────────────────────────────────┐
│  Rehabilitation Protocols           │
├─────────────────────────────────────┤
│  Search: [____________] 🔍          │
│                                     │
│  Filter by:                         │
│  • All Protocols (24)               │
│  • By Region ▾                      │
│    - Spine (10)                     │
│    - Upper Extremity (6)            │
│    - Lower Extremity (5)            │
│    - Postural/Core (3)              │
│  • By Phase ▾                       │
│                                     │
│  ┌─────────────────────────────┐   │
│  │ Ankle Sprain / Instability  │   │
│  │ 32 exercises • 4 phases     │   │
│  └─────────────────────────────┘   │
│  ┌─────────────────────────────┐   │
│  │ Low Back Pain / Lumbar      │   │
│  │ 25 exercises • 4 phases     │   │
│  └─────────────────────────────┘   │
│  ┌─────────────────────────────┐   │
│  │ Shoulder Pain / Rotator Cuff│   │
│  │ 35 exercises • 4 phases     │   │
│  └─────────────────────────────┘   │
│  ... (21 more protocols)            │
└─────────────────────────────────────┘
```

**Interactions**:
- **Search**: Filter protocols by name or condition
- **Filter by Region**: Group by body area
- **Tap Protocol**: Navigate to protocol detail view

### Level 3: Protocol Detail View
```
┌─────────────────────────────────────┐
│  ← Ankle Sprain / Instability       │
├─────────────────────────────────────┤
│  Source: SOAPB Ref 13               │
│  32 exercises • 4 phases            │
│                                     │
│  Phases:                            │
│  ┌─────────────────────────────┐   │
│  │ Phase 1: Acute (Days 0-10)  │   │
│  │ 8 exercises                 │   │
│  │ Goal: Control swelling...   │   │
│  └─────────────────────────────┘   │
│  ┌─────────────────────────────┐   │
│  │ Phase 2: Subacute (Days 10+)│   │
│  │ 10 exercises                │   │
│  │ Goal: Restore strength...   │   │
│  └─────────────────────────────┘   │
│  ┌─────────────────────────────┐   │
│  │ Phase 3: Functional         │   │
│  │ 8 exercises                 │   │
│  │ Goal: Dynamic stability...  │   │
│  └─────────────────────────────┘   │
│  ┌─────────────────────────────┐   │
│  │ Phase 4: Return to Activity │   │
│  │ 6 exercises                 │   │
│  │ Goal: Sport-specific...     │   │
│  └─────────────────────────────┘   │
│                                     │
│  [Generate Patient Handout]         │
└─────────────────────────────────────┘
```

**Interactions**:
- **Tap Phase**: Navigate to phase exercise list
- **Generate Handout**: Export PDF with all protocol exercises

### Level 4: Phase Exercise List
```
┌─────────────────────────────────────┐
│  ← Phase 1: Acute (Days 0-10)       │
├─────────────────────────────────────┤
│  Goal: Control swelling, restore    │
│        gentle motion, maintain      │
│        circulation                  │
│                                     │
│  8 Exercises:                       │
│                                     │
│  ┌─────────────────────────────┐   │
│  │ 1. Ankle Alphabet           │   │
│  │    ROM • Seated/Supine      │   │
│  │    2-3x/day • 1-2 rounds    │   │
│  │    Difficulty: ●○○○○        │   │
│  └─────────────────────────────┘   │
│  ┌─────────────────────────────┐   │
│  │ 2. Ankle Circles            │   │
│  │    ROM • Seated             │   │
│  │    2-3x/day • 10 each dir   │   │
│  │    Difficulty: ●○○○○        │   │
│  └─────────────────────────────┘   │
│  ┌─────────────────────────────┐   │
│  │ 3. Ankle Pumps              │   │
│  │    ROM • Seated/Supine      │   │
│  │    3x/day • 2 sets/15 reps  │   │
│  │    Difficulty: ●○○○○        │   │
│  └─────────────────────────────┘   │
│  ... (5 more exercises)             │
└─────────────────────────────────────┘
```

**Interactions**:
- **Tap Exercise**: Navigate to exercise detail view

### Level 5: Exercise Detail View
```
┌─────────────────────────────────────┐
│  ← Ankle Alphabet                   │
├─────────────────────────────────────┤
│  Category: ROM                      │
│  Position: Seated or Supine         │
│  Equipment: None                    │
│  Body Region: Ankle                 │
│  Difficulty: ●○○○○                  │
│  Load Level: Non-Weight Bearing     │
│                                     │
│  Purpose:                           │
│  Promote active range of motion     │
│  through all planes without load    │
│                                     │
│  Instructions:                      │
│  ┌─────────────────────────────┐   │
│  │ Step 1 of 5                 │   │
│  │ Sit comfortably with leg    │   │
│  │ extended, foot off ground   │   │
│  │                             │   │
│  │ [🔊 Play] [← Prev] [Next →] │   │
│  └─────────────────────────────┘   │
│                                     │
│  All Steps:                         │
│  1. ✓ Sit comfortably...            │
│  2. Use your big toe to trace...    │
│  3. Move only the ankle...          │
│  4. Make letters as large as...     │
│  5. Rest if fatigued...             │
│                                     │
│  Dosage:                            │
│  • Sets: 1-2 rounds                 │
│  • Reps: Complete alphabet          │
│  • Frequency: 2-3x/day              │
│  • Duration: 1-2 min per set        │
│                                     │
│  Avoid:                             │
│  • Moving entire leg instead of     │
│    just ankle                       │
│  • Rushing through letters          │
│  • Pushing through pain             │
│                                     │
│  Appears in Phases: 1, 2            │
│                                     │
│  [Add to Custom Protocol]           │
│  [Print Exercise Card]              │
└─────────────────────────────────────┘
```

**Interactions**:
- **🔊 Play**: Voice coaching reads current step
- **Prev/Next**: Navigate between steps
- **Step List**: Tap any step to jump to it
- **Print Exercise Card**: Export PDF for patient

## Voice Coaching Feature

### Step-by-Step Voice Coaching
**Enabled by structured instructions** (see `structured-instructions-ai.md`)

**SwiftUI Implementation**:
```swift
struct ExerciseDetailView: View {
    @State private var currentStep = 1
    @StateObject private var voiceCoach = ExerciseVoiceCoach()

    var body: some View {
        VStack {
            // Current step display
            VStack(alignment: .leading, spacing: 12) {
                Text("Step \(currentStep) of \(exercise.instructions.count)")
                    .font(.caption)
                    .foregroundStyle(.secondary)

                Text(currentInstruction)
                    .font(.title3)
                    .padding()
                    .background(Color.accentColor.opacity(0.1))
                    .cornerRadius(12)
            }

            // Voice controls
            HStack(spacing: 20) {
                Button(action: { voiceCoach.speak(step: currentInstruction) }) {
                    Label("Play", systemImage: "speaker.wave.2.fill")
                }

                Button(action: previousStep) {
                    Label("Previous", systemImage: "chevron.left")
                }
                .disabled(currentStep == 1)

                Button(action: nextStep) {
                    Label("Next", systemImage: "chevron.right")
                }
                .disabled(currentStep == exercise.instructions.count)
            }
            .padding()
        }
    }
}
```

### Voice Coach Service
```swift
class ExerciseVoiceCoach: ObservableObject {
    private let synthesizer = AVSpeechSynthesizer()

    func speak(step: InstructionStep) {
        let utterance = AVSpeechUtterance(string: """
        Step \(step.step).
        \(step.instruction)
        """)

        utterance.rate = 0.5  // Slower for clarity
        utterance.voice = AVSpeechSynthesisVoice(language: "en-US")

        synthesizer.speak(utterance)
    }

    func speakPhaseGoal(_ goal: String) {
        let utterance = AVSpeechUtterance(string: "Phase goal: \(goal)")
        synthesizer.speak(utterance)
    }
}
```

## Data Loading Strategy

### SwiftData Models

```swift
import SwiftData
import Foundation

@Model
class ExerciseLibraryProtocol {
    var protocolRef: String
    var protocolName: String
    var sourceFile: String
    var exerciseCount: Int
    var phaseCount: Int

    @Relationship(deleteRule: .cascade)
    var exercises: [Exercise]

    init(protocolRef: String, protocolName: String, sourceFile: String, exerciseCount: Int, phaseCount: Int) {
        self.protocolRef = protocolRef
        self.protocolName = protocolName
        self.sourceFile = sourceFile
        self.exerciseCount = exerciseCount
        self.phaseCount = phaseCount
        self.exercises = []
    }
}

@Model
class Exercise {
    @Attribute(.unique) var exerciseID: UUID
    var name: String
    var category: String
    var purpose: String
    var positions: [String]
    var bodyRegions: [String]
    var equipment: [String]
    var difficulty: Int
    var loadLevel: String
    var sourceFile: String
    var sourceProtocol: String

    var instructionsData: Data  // JSON-encoded [InstructionStep]
    var dosageData: Data        // JSON-encoded ExerciseDosage
    var cuesToAvoidData: Data   // JSON-encoded [String]
    var phasesData: Data        // JSON-encoded [ExercisePhase]

    @Relationship(inverse: \ExerciseLibraryProtocol.exercises)
    var protocol: ExerciseLibraryProtocol?

    // Computed properties for decoded data
    var instructions: [InstructionStep] {
        get { (try? JSONDecoder().decode([InstructionStep].self, from: instructionsData)) ?? [] }
    }

    var dosage: ExerciseDosage? {
        get { try? JSONDecoder().decode(ExerciseDosage.self, from: dosageData) }
    }

    var cuesToAvoid: [String] {
        get { (try? JSONDecoder().decode([String].self, from: cuesToAvoidData)) ?? [] }
    }

    var phases: [ExercisePhase] {
        get { (try? JSONDecoder().decode([ExercisePhase].self, from: phasesData)) ?? [] }
    }
}

struct InstructionStep: Codable, Identifiable {
    var id: Int { step }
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

struct ExercisePhase: Codable {
    let phaseNumber: Int
    let phaseName: String
    let goal: String
}
```

### JSON Import on First Launch

```swift
class ExerciseLibraryImporter {
    func importLibraryIfNeeded(context: ModelContext) async {
        // Check if already imported
        let descriptor = FetchDescriptor<ExerciseLibraryProtocol>()
        let existingCount = (try? context.fetchCount(descriptor)) ?? 0

        guard existingCount == 0 else {
            print("✅ Exercise library already imported (\(existingCount) protocols)")
            return
        }

        print("📚 Importing exercise library from JSON...")

        // Load library index
        guard let indexURL = Bundle.main.url(forResource: "library_index", withExtension: "json"),
              let indexData = try? Data(contentsOf: indexURL),
              let index = try? JSONDecoder().decode(LibraryIndex.self, from: indexData) else {
            print("❌ Failed to load library index")
            return
        }

        // Import each protocol
        for protocolMeta in index.protocols {
            await importProtocol(filename: protocolMeta.outputFile, context: context)
        }

        try? context.save()
        print("✅ Imported \(index.totalProtocols) protocols with \(index.totalExercises) exercises")
    }

    private func importProtocol(filename: String, context: ModelContext) async {
        // Load protocol JSON from bundle
        let filenameWithoutExt = filename.replacingOccurrences(of: ".json", with: "")
        guard let protocolURL = Bundle.main.url(forResource: filenameWithoutExt,
                                                 withExtension: "json",
                                                 subdirectory: "ExerciseLibrary/protocols"),
              let protocolData = try? Data(contentsOf: protocolURL),
              let protocolJSON = try? JSONDecoder().decode(ProtocolJSON.self, from: protocolData) else {
            print("❌ Failed to load protocol: \(filename)")
            return
        }

        // Create protocol model
        let protocol = ExerciseLibraryProtocol(
            protocolRef: protocolJSON.protocolRef,
            protocolName: protocolJSON.protocolName,
            sourceFile: protocolJSON.sourceFile,
            exerciseCount: protocolJSON.totalExercises,
            phaseCount: protocolJSON.phases
        )
        context.insert(protocol)

        // Create exercise models
        for exerciseJSON in protocolJSON.exercises {
            let exercise = Exercise(from: exerciseJSON)
            exercise.protocol = protocol
            context.insert(exercise)
        }
    }
}
```

### Lazy Loading by Protocol

```swift
struct ProtocolDetailView: View {
    let protocolRef: String

    @Query private var exercises: [Exercise]

    init(protocolRef: String) {
        self.protocolRef = protocolRef

        // Filter exercises for this protocol only
        let predicate = #Predicate<Exercise> { exercise in
            exercise.protocol?.protocolRef == protocolRef
        }
        _exercises = Query(filter: predicate, sort: \Exercise.name)
    }

    var body: some View {
        List {
            ForEach(groupedByPhase) { phase in
                Section(header: Text(phase.name)) {
                    ForEach(phase.exercises) { exercise in
                        NavigationLink(destination: ExerciseDetailView(exercise: exercise)) {
                            ExerciseRow(exercise: exercise)
                        }
                    }
                }
            }
        }
    }
}
```

## Search and Filtering

### Search Implementation

```swift
struct ProtocolBrowserView: View {
    @Query private var allProtocols: [ExerciseLibraryProtocol]
    @State private var searchText = ""
    @State private var selectedRegion: BodyRegion? = nil

    var filteredProtocols: [ExerciseLibraryProtocol] {
        var protocols = allProtocols

        // Filter by search text
        if !searchText.isEmpty {
            protocols = protocols.filter { protocol in
                protocol.protocolName.localizedCaseInsensitiveContains(searchText)
            }
        }

        // Filter by body region
        if let region = selectedRegion {
            protocols = protocols.filter { protocol in
                region.matches(protocol.protocolName)
            }
        }

        return protocols
    }

    var body: some View {
        List {
            Section {
                Picker("Filter by Region", selection: $selectedRegion) {
                    Text("All Protocols").tag(nil as BodyRegion?)
                    ForEach(BodyRegion.allCases) { region in
                        Text(region.displayName).tag(region as BodyRegion?)
                    }
                }
            }

            ForEach(filteredProtocols) { protocol in
                NavigationLink(destination: ProtocolDetailView(protocolRef: protocol.protocolRef)) {
                    ProtocolRow(protocol: protocol)
                }
            }
        }
        .searchable(text: $searchText, prompt: "Search protocols")
    }
}

enum BodyRegion: String, CaseIterable, Identifiable {
    case spine = "Spine"
    case upperExtremity = "Upper Extremity"
    case lowerExtremity = "Lower Extremity"
    case posturalCore = "Postural/Core"

    var id: String { rawValue }
    var displayName: String { rawValue }

    func matches(_ protocolName: String) -> Bool {
        let name = protocolName.lowercased()
        switch self {
        case .spine:
            return name.contains("cervical") || name.contains("neck") ||
                   name.contains("thoracic") || name.contains("lumbar") ||
                   name.contains("back") || name.contains("whiplash")
        case .upperExtremity:
            return name.contains("shoulder") || name.contains("elbow") ||
                   name.contains("wrist") || name.contains("tmj")
        case .lowerExtremity:
            return name.contains("hip") || name.contains("knee") ||
                   name.contains("ankle") || name.contains("foot")
        case .posturalCore:
            return name.contains("core") || name.contains("scoliosis") ||
                   name.contains("posture") || name.contains("kyphosis")
        }
    }
}
```

## Platform Adaptation

### macOS: NavigationSplitView
```swift
struct ReferenceLibraryView: View {
    @State private var selectedCard: ReferenceCard? = .rehabilitationProtocols
    @State private var selectedProtocol: ExerciseLibraryProtocol?

    var body: some View {
        NavigationSplitView {
            // Sidebar: Reference cards
            List(ReferenceCard.allCases, selection: $selectedCard) { card in
                Label(card.title, systemImage: card.icon)
            }
            .navigationTitle("Reference Library")
        } content: {
            // Middle: Protocol list or exercise browser
            if selectedCard == .rehabilitationProtocols {
                ProtocolBrowserView(selectedProtocol: $selectedProtocol)
            }
        } detail: {
            // Right: Protocol detail or exercise detail
            if let protocol = selectedProtocol {
                ProtocolDetailView(protocolRef: protocol.protocolRef)
            } else {
                Text("Select a protocol")
                    .foregroundStyle(.secondary)
            }
        }
    }
}
```

### iOS: NavigationStack
```swift
struct ReferenceLibraryView: View {
    var body: some View {
        NavigationStack {
            ScrollView {
                LazyVGrid(columns: [GridItem(.adaptive(minimum: 160))]) {
                    ForEach(ReferenceCard.allCases) { card in
                        NavigationLink(value: card) {
                            ReferenceCardView(card: card)
                        }
                    }
                }
                .padding()
            }
            .navigationTitle("Reference Library")
            .navigationDestination(for: ReferenceCard.self) { card in
                switch card {
                case .rehabilitationProtocols:
                    ProtocolBrowserView()
                default:
                    Text(card.title) // Existing cards
                }
            }
        }
    }
}
```

## Patient Handout Generation

### PDF Export Service

```swift
class PatientHandoutGenerator {
    func generateProtocolHandout(protocol: ExerciseLibraryProtocol) -> PDFDocument {
        let pdfMetadata = [
            kCGPDFContextCreator: "PAB - Practice Scribe",
            kCGPDFContextTitle: "\(protocol.protocolName) - Rehabilitation Protocol"
        ]
        let format = UIGraphicsPDFRendererFormat()
        format.documentInfo = pdfMetadata as [String: Any]

        let pageRect = CGRect(x: 0, y: 0, width: 612, height: 792) // US Letter
        let renderer = UIGraphicsPDFRenderer(bounds: pageRect, format: format)

        let data = renderer.pdfData { context in
            // Title page
            context.beginPage()
            drawTitlePage(protocol: protocol, in: pageRect)

            // Group exercises by phase
            for (phaseNumber, exercises) in exercisesByPhase(protocol.exercises) {
                context.beginPage()
                drawPhaseExercises(
                    phaseNumber: phaseNumber,
                    exercises: exercises,
                    in: pageRect
                )
            }
        }

        return PDFDocument(data: data)!
    }

    private func drawTitlePage(protocol: ExerciseLibraryProtocol, in rect: CGRect) {
        // Title
        let title = protocol.protocolName
        let titleAttributes: [NSAttributedString.Key: Any] = [
            .font: UIFont.systemFont(ofSize: 24, weight: .bold),
            .foregroundColor: UIColor.black
        ]
        title.draw(at: CGPoint(x: 50, y: 50), withAttributes: titleAttributes)

        // Metadata
        let metadata = """
        Source: \(protocol.sourceFile)
        Total Exercises: \(protocol.exerciseCount)
        Phases: \(protocol.phaseCount)
        """
        let metaAttributes: [NSAttributedString.Key: Any] = [
            .font: UIFont.systemFont(ofSize: 14),
            .foregroundColor: UIColor.darkGray
        ]
        metadata.draw(at: CGPoint(x: 50, y: 100), withAttributes: metaAttributes)
    }

    private func drawPhaseExercises(phaseNumber: Int, exercises: [Exercise], in rect: CGRect) {
        var yOffset: CGFloat = 50

        // Phase header
        let phaseTitle = "Phase \(phaseNumber)"
        // ... draw phase header

        // Exercise cards
        for exercise in exercises {
            drawExerciseCard(exercise: exercise, at: yOffset, in: rect)
            yOffset += 150 // Space between exercises
        }
    }

    private func drawExerciseCard(exercise: Exercise, at yOffset: CGFloat, in rect: CGRect) {
        // Exercise name
        // Instructions (numbered steps)
        // Dosage parameters
        // Cues to avoid
    }
}
```

## Testing Strategy

### Unit Tests
```swift
class ExerciseLibraryTests: XCTestCase {
    func testProtocolImport() async throws {
        let context = ModelContext(...)
        let importer = ExerciseLibraryImporter()

        await importer.importLibraryIfNeeded(context: context)

        let descriptor = FetchDescriptor<ExerciseLibraryProtocol>()
        let protocols = try context.fetch(descriptor)

        XCTAssertEqual(protocols.count, 24, "Should import 24 protocols")
    }

    func testExerciseCount() throws {
        let descriptor = FetchDescriptor<Exercise>()
        let exercises = try context.fetch(descriptor)

        XCTAssertEqual(exercises.count, 649, "Should import 649 exercises")
    }

    func testUniqueExerciseIDs() throws {
        let exercises = try context.fetch(FetchDescriptor<Exercise>())
        let ids = exercises.map { $0.exerciseID }
        let uniqueIDs = Set(ids)

        XCTAssertEqual(ids.count, uniqueIDs.count, "All exercise IDs should be unique")
    }
}
```

### UI Tests
```swift
class ReferenceLibraryUITests: XCTestCase {
    func testNavigateToProtocol() {
        let app = XCUIApplication()
        app.launch()

        // Tap Reference Library
        app.buttons["Reference Library"].tap()

        // Tap Rehabilitation Protocols card
        app.buttons["Rehabilitation Protocols"].tap()

        // Search for "Ankle"
        let searchField = app.searchFields.firstMatch
        searchField.tap()
        searchField.typeText("Ankle")

        // Verify result appears
        XCTAssertTrue(app.staticTexts["Ankle Sprain / Instability"].exists)

        // Tap protocol
        app.buttons["Ankle Sprain / Instability"].tap()

        // Verify phases appear
        XCTAssertTrue(app.staticTexts["Phase 1: Acute"].exists)
    }
}
```

## Implementation Checklist

### Phase 1: Data Layer
- [ ] Create SwiftData models (Exercise, ExerciseLibraryProtocol)
- [ ] Add JSON files to app bundle (protocols/*.json + library_index.json)
- [ ] Implement JSON importer
- [ ] Test import with all 649 exercises
- [ ] Verify unique UUIDs in database

### Phase 2: Basic UI
- [ ] Add "Rehabilitation Protocols" card to Reference Library
- [ ] Implement ProtocolBrowserView (list of 24 protocols)
- [ ] Implement ProtocolDetailView (phases + exercises)
- [ ] Implement ExerciseDetailView (full exercise info)
- [ ] Platform adaptation (macOS NavigationSplitView, iOS NavigationStack)

### Phase 3: Search and Filtering
- [ ] Add search bar to ProtocolBrowserView
- [ ] Implement body region filter
- [ ] Implement category filter (ROM, Strengthening, etc.)
- [ ] Implement phase filter

### Phase 4: Voice Coaching
- [ ] Create ExerciseVoiceCoach service
- [ ] Add voice controls to ExerciseDetailView
- [ ] Implement step-by-step navigation
- [ ] Add Siri Shortcuts for "Read next step"

### Phase 5: Patient Handouts
- [ ] Implement PDF generator for protocols
- [ ] Implement PDF generator for individual exercises
- [ ] Add "Generate Handout" buttons
- [ ] Test PDF output quality

### Phase 6: Polish
- [ ] Add loading states
- [ ] Add error handling
- [ ] Add favorites/bookmarks
- [ ] Add recent protocols history
- [ ] Accessibility audit (VoiceOver, Dynamic Type)

## Future: Clinical Workflow Integration

**After standalone UI is solid**, connect to clinical intelligence:

### Phase 7: AI-Powered Recommendations
- [ ] Analyze exam findings → suggest protocols
- [ ] Extract ICD-10 codes → match to protocols
- [ ] Identify body regions → filter exercises
- [ ] Track patient history → personalize recommendations

### Phase 8: SOAP Note Integration
- [ ] Add "Prescribe Exercises" button in SOAP plan section
- [ ] Auto-populate exercises from AI recommendations
- [ ] Customize dosage per patient
- [ ] Generate plan narrative from prescribed exercises

### Phase 9: Patient Compliance Tracking
- [ ] Patient portal for viewing assigned exercises
- [ ] Check-in system for completion tracking
- [ ] Progress photos and notes
- [ ] Outcome measurement integration

## Success Metrics

### Phase 1-6 (Standalone UI)
- [ ] All 649 exercises accessible in app
- [ ] Search returns results in <100ms
- [ ] Voice coaching works for all exercises
- [ ] PDF handouts generate successfully
- [ ] Zero SwiftData crashes or data loss
- [ ] John can access protocols in production app

### Phase 7-9 (Clinical Workflow)
- [ ] AI recommendations match John's clinical judgment >90%
- [ ] Exercise prescription time reduced by 50%
- [ ] Patient compliance increases 20%
- [ ] Outcome measurements show protocol effectiveness

## Notes
- **No ViewModels** - Use @State, @Query, @Environment patterns
- **Local Config Pattern** - If complex views, scope config structs to files
- **Source of Truth** - John's Google Docs, never edit JSON directly
- **HIPAA Compliance** - Exercise library has no PHI, patient assignments will
- **On-Device AI** - All processing local, no cloud dependencies
