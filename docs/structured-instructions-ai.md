# Structured Instructions for AI Voice Assistant

## Overview

Exercise instructions are stored as structured steps with explicit numbering, enabling AI-powered voice-guided exercise coaching.

## JSON Format

```json
{
  "exerciseID": "ref31_ex001",
  "name": "Epley Maneuver (Posterior Canal BPPV)",
  "instructions": [
    {
      "step": 1,
      "instruction": "Sit upright; turn head 45° toward affected ear."
    },
    {
      "step": 2,
      "instruction": "Lie back quickly with head still turned; hold 30–60 sec."
    },
    {
      "step": 3,
      "instruction": "Turn head 90° to opposite side; hold 30–60 sec."
    },
    {
      "step": 4,
      "instruction": "Roll body onto side (nose angled toward floor); hold 30 sec."
    },
    {
      "step": 5,
      "instruction": "Sit up slowly; rest 1–2 min."
    }
  ]
}
```

## Use Cases

### 1. Voice-Guided Exercise Coaching

**Scenario:** Patient performs Epley Maneuver at home with AI voice guidance

```swift
class ExerciseCoach: ObservableObject {
    @Published var currentStep: Int = 1
    @Published var isCoaching: Bool = false

    let exercise: BaseExercise
    let synthesizer = AVSpeechSynthesizer()

    func startCoaching() {
        isCoaching = true
        currentStep = 1
        speakStep(1)
    }

    func speakStep(_ stepNumber: Int) {
        guard let step = exercise.instructions.first(where: { $0.step == stepNumber }) else {
            finishCoaching()
            return
        }

        let utterance = AVSpeechUtterance(string: """
        Step \(step.step) of \(exercise.instructions.count).
        \(step.instruction)
        """)

        synthesizer.speak(utterance)
    }

    func nextStep() {
        currentStep += 1
        if currentStep <= exercise.instructions.count {
            speakStep(currentStep)
        } else {
            finishCoaching()
        }
    }

    func previousStep() {
        if currentStep > 1 {
            currentStep -= 1
            speakStep(currentStep)
        }
    }

    func repeatStep() {
        speakStep(currentStep)
    }
}
```

**Voice Commands:**
- "Next step" → Advance to next instruction
- "Previous step" → Go back one step
- "Repeat" → Hear current step again
- "Where am I?" → "You're on step 3 of 5"

### 2. Progress Tracking UI

```swift
struct ExerciseCoachingView: View {
    @StateObject var coach: ExerciseCoach

    var body: some View {
        VStack(spacing: 20) {
            // Progress indicator
            ProgressView(
                value: Double(coach.currentStep),
                total: Double(coach.exercise.instructions.count)
            )
            .progressViewStyle(.linear)

            // Current step display
            Text("Step \(coach.currentStep) of \(coach.exercise.instructions.count)")
                .font(.caption)
                .foregroundColor(.secondary)

            // Instruction card
            if let step = coach.exercise.instructions.first(where: { $0.step == coach.currentStep }) {
                VStack(alignment: .leading, spacing: 8) {
                    Text("Step \(step.step)")
                        .font(.headline)

                    Text(step.instruction)
                        .font(.body)
                }
                .frame(maxWidth: .infinity, alignment: .leading)
                .padding()
                .background(Color(.systemBackground))
                .cornerRadius(12)
            }

            // Navigation controls
            HStack(spacing: 20) {
                Button("Previous") {
                    coach.previousStep()
                }
                .disabled(coach.currentStep == 1)

                Button("Repeat") {
                    coach.repeatStep()
                }

                Button("Next") {
                    coach.nextStep()
                }
                .disabled(coach.currentStep == coach.exercise.instructions.count)
            }
            .buttonStyle(.bordered)
        }
        .padding()
    }
}
```

### 3. Apple Intelligence Integration

**Siri Shortcuts:**

```swift
struct StartExerciseCoachingIntent: AppIntent {
    static var title: LocalizedStringResource = "Start Exercise Coaching"

    @Parameter(title: "Exercise")
    var exercise: BaseExercise

    func perform() async throws -> some IntentResult {
        // Load exercise with structured instructions
        let coach = ExerciseCoach(exercise: exercise)
        coach.startCoaching()

        return .result(
            dialog: "Starting \(exercise.name). Step 1 of \(exercise.instructions.count): \(exercise.instructions[0].instruction)"
        )
    }
}
```

**Voice Activation:**
- "Hey Siri, start Epley Maneuver coaching"
- "Hey Siri, what's the next step?"
- "Hey Siri, repeat the current instruction"

### 4. Smart Watch Integration

**WatchOS Voice Coaching:**

```swift
struct WatchExerciseCoachingView: View {
    @StateObject var coach: ExerciseCoach

    var body: some View {
        VStack {
            // Large step number
            Text("\(coach.currentStep)")
                .font(.system(size: 60, weight: .bold))
                .foregroundColor(.accentColor)

            Text("of \(coach.exercise.instructions.count)")
                .font(.caption)

            // Current instruction
            ScrollView {
                Text(currentInstruction)
                    .font(.body)
                    .multilineTextAlignment(.center)
            }

            // Digital crown hint
            Text("Turn crown for next step")
                .font(.caption2)
                .foregroundColor(.secondary)
        }
        .focusable()
        .digitalCrownRotation(
            $coach.currentStep,
            from: 1,
            through: coach.exercise.instructions.count,
            by: 1
        )
    }

    var currentInstruction: String {
        coach.exercise.instructions.first(where: { $0.step == coach.currentStep })?.instruction ?? ""
    }
}
```

### 5. On-Device AI Coaching

**Apple Intelligence Prompt Template:**

```markdown
You are an exercise coaching assistant. Guide the patient through this exercise step-by-step.

**Exercise:** {{exercise_name}}
**Current Step:** {{current_step}} of {{total_steps}}
**Instruction:** {{step_instruction}}

**Respond to patient questions about:**
- How to perform the current step correctly
- Common mistakes to avoid
- When to move to the next step
- Modifications if they have difficulty

Keep responses concise and encouraging. Focus on safety.
```

**Example Interaction:**

```
Patient: "I'm on step 2 of the Epley Maneuver. How long should I hold this position?"

AI: "For step 2, you should lie back with your head turned and hold for 30 to 60 seconds.
You might feel some dizziness - that's normal and usually means the treatment is working.
Stay in position until the dizziness stops or you've held for the full minute. Ready to
continue to step 3?"
```

### 6. Video Sync (Future Enhancement)

```json
{
  "step": 2,
  "instruction": "Lie back quickly with head still turned; hold 30–60 sec.",
  "video_timestamp": "0:15",
  "video_end_timestamp": "1:15",
  "duration_seconds": 60
}
```

**Video player syncs to current step:**
- Step 2 selected → Video jumps to 0:15
- Video plays step 2 demonstration
- Auto-advances to step 3 at 1:15

### 7. Compliance Tracking

```swift
struct ExerciseSession: Codable {
    let exerciseID: String
    let date: Date
    var stepsCompleted: [CompletedStep]
    var wasVoiceCoached: Bool
    var totalDuration: TimeInterval
}

struct CompletedStep: Codable {
    let step: Int
    let instruction: String
    let timestamp: Date
    let userConfirmedCompletion: Bool
    let difficultRating: Int?  // 1-5 scale
    let notes: String?
}
```

**Analytics:**
- "Patient completed steps 1-3 but struggled with step 4"
- "Average time per step: 45 seconds"
- "Used voice coaching: Yes"
- "Reported difficulty: 3/5 on step 4"

## Benefits

### For Patients

✅ **Hands-free guidance** - Voice coaching while performing exercises
✅ **Clear progress** - "Step 3 of 5" provides motivation
✅ **Repeatability** - Can replay any step without scrolling
✅ **Confidence** - AI assistant answers questions in real-time
✅ **Accessibility** - Voice guidance for vision-impaired patients

### For Clinicians

✅ **Compliance tracking** - See which steps patients complete
✅ **Identify challenges** - "Patients struggle with step 4"
✅ **Modify prescriptions** - Skip step 3 if too difficult
✅ **Remote monitoring** - Track home exercise adherence

### Technical Benefits

✅ **Structured data** - Easy to query, filter, validate
✅ **AI-ready** - Perfect format for LLM prompts
✅ **Version control** - Can track changes to individual steps
✅ **Localization** - Translate steps independently
✅ **Future-proof** - Can add duration, video, images per step

## Example: AI Coaching Prompt

```swift
func generateCoachingPrompt(exercise: BaseExercise, currentStep: Int) -> String {
    let step = exercise.instructions[currentStep - 1]

    return """
    You are a rehabilitation exercise coach. The patient is performing:

    **Exercise:** \(exercise.name)
    **Purpose:** \(exercise.purpose)
    **Current Step:** \(step.step) of \(exercise.instructions.count)
    **Instruction:** \(step.instruction)

    **All Steps:**
    \(exercise.instructions.map { "Step \($0.step): \($0.instruction)" }.joined(separator: "\n"))

    The patient may ask you:
    - How to perform this step correctly
    - What they should feel
    - Common mistakes to avoid
    - When to move to the next step
    - How to modify if it's too difficult

    Keep responses short (2-3 sentences), encouraging, and focused on safety.
    Never recommend skipping steps without clinical supervision.
    """
}
```

## Future Enhancements

### Step Metadata (v2)

```json
{
  "step": 2,
  "instruction": "Lie back quickly with head still turned; hold 30–60 sec.",
  "duration_seconds": 45,
  "video_timestamp": "0:15",
  "image_url": "exercises/epley_step2.jpg",
  "common_mistakes": [
    "Moving head too slowly",
    "Not holding position long enough"
  ],
  "cues": [
    "You should feel some dizziness",
    "Keep chin tucked"
  ]
}
```

### Voice Command Recognition

```swift
// Recognize patient voice commands
struct VoiceCommands {
    static let next = ["next", "next step", "continue", "go ahead"]
    static let previous = ["back", "previous", "go back", "last step"]
    static let repeat = ["repeat", "again", "say that again"]
    static let help = ["help", "I don't understand", "what should I do"]
}
```

### Biometric Integration

```swift
struct BiometricFeedback {
    let heartRate: Int?
    let breathingRate: Int?  // From Apple Watch
    let postureDetection: String?  // From camera/sensors
}

// AI adjusts coaching based on biometrics
"Your heart rate is elevated. Let's pause and take a breath before step 4."
```

## Implementation Priority

**Phase 1 (Current):** ✅
- Structured step format in JSON
- Basic SwiftUI step-by-step display

**Phase 2 (Next):**
- Voice coaching with AVSpeechSynthesizer
- Step navigation UI
- Progress tracking

**Phase 3 (Future):**
- Apple Intelligence integration
- Siri Shortcuts
- Compliance tracking

**Phase 4 (Advanced):**
- Video sync
- Biometric feedback
- AR guidance (overlay instructions on camera view)
