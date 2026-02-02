#!/usr/bin/env python3
"""
Convert SOAPB_Ref rehab protocols to exercise_library.json

Usage:
    uv run python scripts/convert.py source/SOAPB_Ref31_Rehab_VestibularBalance.txt
    uv run python scripts/convert.py --all  # Process all files in source/
"""

import re
import json
import click
import uuid
from pathlib import Path
from typing import List, Dict, Any
from datetime import datetime


def parse_protocol_file(file_path: Path) -> Dict[str, Any]:
    """Parse a single SOAPB_Ref protocol file."""

    content = file_path.read_text(encoding='utf-8')

    # Extract protocol metadata
    protocol_name = extract_protocol_name(content)
    focus = extract_focus(content)

    # Parse phases
    phases = parse_phases(content)

    # Extract notes section
    notes = extract_notes_section(content)

    return {
        'protocol_name': protocol_name,
        'focus': focus,
        'source_file': file_path.name,
        'phases': phases,
        'notes': notes
    }


def extract_protocol_name(content: str) -> str:
    """Extract protocol name from markdown header."""
    match = re.search(r'# SOAPB Reference:\s*(.+?)(?=\n)', content)
    return match.group(1).strip() if match else "Unknown Protocol"


def extract_focus(content: str) -> str:
    """Extract focus/description line."""
    match = re.search(r'Focus:\s*(.+?)(?=\n)', content)
    return match.group(1).strip() if match else ""


def parse_phases(content: str) -> List[Dict[str, Any]]:
    """Extract phases from protocol content."""

    phases = []

    # Split on "## Phase X:" headers
    phase_pattern = r'## Phase \d+:\s*(.+?)(?=\n)'
    phase_splits = re.split(phase_pattern, content)

    # Process each phase (pairs of name + content)
    for i in range(1, len(phase_splits), 2):
        phase_header = phase_splits[i].strip()
        phase_content = phase_splits[i + 1] if i + 1 < len(phase_splits) else ""

        # Parse phase header: "Acute (Symptom Control & Repositioning)"
        # Extract just the phase name and optional description in parens
        match = re.match(r'(.+?)\s*\((.+?)\)', phase_header)
        if match:
            phase_name = match.group(1).strip()
            phase_description = match.group(2).strip()
        else:
            phase_name = phase_header.strip()
            phase_description = ""

        # Extract goal
        goal_match = re.search(r'Goal:\s*(.+?)(?=\n\n|\n\d+\.)', phase_content, re.DOTALL)
        goal = goal_match.group(1).strip() if goal_match else ""

        # Extract exercises
        exercises = parse_exercises(phase_content)

        # Classify phase (Acute, Subacute, Chronic)
        classification = classify_phase(phase_name)

        phases.append({
            'name': phase_name,
            'description': phase_description,
            'goal': goal,
            'classification': classification,
            'exercises': exercises
        })

    return phases


def parse_exercises(phase_content: str) -> List[Dict[str, Any]]:
    """Extract individual exercises from phase content."""

    exercises = []

    # Match numbered exercises: "1. **Exercise Name**"
    # Use non-greedy match and lookahead for next numbered exercise or end of section
    exercise_pattern = r'(\d+)\.\s+\*\*(.+?)\*\*\s*\n((?:(?!\n\d+\.\s+\*\*|\n##|\n###).)+)'

    matches = re.finditer(exercise_pattern, phase_content, re.DOTALL)

    for match in matches:
        number = int(match.group(1))
        name = match.group(2).strip()
        content = match.group(3).strip()

        # Parse exercise details
        purpose = extract_field(content, 'Purpose')
        instructions = extract_instructions(content)
        dosage = extract_dosage(content)

        exercises.append({
            'number': number,
            'name': name,
            'purpose': purpose,
            'instructions': instructions,
            **dosage
        })

    return exercises


def extract_field(content: str, field_name: str) -> str:
    """Extract a labeled field like 'Purpose: ...'"""
    pattern = rf'{field_name}:\s*(.+?)(?=\n\s*-|\n\s*\d+\.|\n\n|$)'
    match = re.search(pattern, content, re.IGNORECASE | re.DOTALL)
    return match.group(1).strip() if match else ""


def extract_instructions(content: str) -> List[Dict[str, Any]]:
    """Extract step-by-step instructions with structured step numbers."""

    instructions = []
    step_number = 1

    # Look for "Step sequence:" section first
    step_section = re.search(r'Step sequence:\s*\n((?:\s+\d+\..*\n?)+)', content, re.DOTALL)
    if step_section:
        step_text = step_section.group(1)
        for line in step_text.split('\n'):
            step_match = re.match(r'^\s+\d+\.\s+(.+)$', line)
            if step_match:
                instructions.append({
                    "step": step_number,
                    "instruction": step_match.group(1).strip()
                })
                step_number += 1
        return instructions

    # Otherwise look for numbered or bulleted items
    lines = content.split('\n')
    for line in lines:
        # Numbered steps: "1. ..." or "   1. ..."
        step_match = re.match(r'^\s*\d+\.\s+(.+)$', line)
        if step_match:
            instructions.append({
                "step": step_number,
                "instruction": step_match.group(1).strip()
            })
            step_number += 1
            continue

        # Bullet points: "- ..." or "   - ..."
        bullet_match = re.match(r'^\s*[-•]\s+(.+)$', line)
        if bullet_match:
            instructions.append({
                "step": step_number,
                "instruction": bullet_match.group(1).strip()
            })
            step_number += 1

    return instructions


def extract_dosage(content: str) -> Dict[str, str]:
    """Extract sets, reps, frequency, duration from exercise content."""

    dosage = {}

    # Look for common dosage patterns
    # Examples: "2 sets", "10 reps", "2-3x/day", "30 sec"

    # Sets: "2 sets", "2-3 sets"
    sets_match = re.search(r'(\d+[-–]\d+|\d+)\s+(?:set|rep)s?\b', content, re.IGNORECASE)
    if sets_match:
        dosage['sets'] = sets_match.group(1)

    # Reps: "10 reps", "5 repetitions each side"
    reps_match = re.search(r'(\d+[-–]\d+|\d+)\s+(?:rep|repetition)s?', content, re.IGNORECASE)
    if reps_match:
        dosage['reps'] = reps_match.group(1)

    # Frequency: "2-3x/day", "once or twice daily"
    freq_match = re.search(r'(\d+[-–]\d+x?/day|once.*daily|twice.*daily|\d+x/week)', content, re.IGNORECASE)
    if freq_match:
        dosage['frequency'] = freq_match.group(1)

    # Duration/Hold: "30 sec", "1-2 min", "20-30 sec hold"
    duration_match = re.search(r'(\d+[-–]\d+|\d+)\s*(?:sec|second|min|minute)s?(?:\s+hold)?', content, re.IGNORECASE)
    if duration_match:
        dosage['duration'] = duration_match.group(0).strip()

    # Look for "Perform ..." pattern
    perform_match = re.search(r'Perform\s+(.+?)(?:\.|$)', content, re.IGNORECASE)
    if perform_match and not dosage:
        dosage['instructions'] = perform_match.group(1).strip()

    return dosage


def classify_phase(phase_name: str) -> str:
    """Map phase name to condition classification (Acute, Subacute, Chronic)."""

    phase_lower = phase_name.lower()

    if 'acute' in phase_lower:
        return 'Acute'
    elif 'subacute' in phase_lower:
        return 'Subacute'
    elif 'chronic' in phase_lower or 'maintenance' in phase_lower:
        return 'Chronic'
    else:
        return 'Subacute'  # default


def extract_notes_section(content: str) -> Dict[str, Any]:
    """Extract the Notes section at end of protocol."""

    notes = {}

    # Find "### Notes:" section
    notes_match = re.search(r'### Notes:\s*\n((?:(?!##).)+)', content, re.DOTALL)
    if not notes_match:
        return notes

    notes_content = notes_match.group(1)

    # Extract CPT codes
    cpt_match = re.search(r'CPT:\s*\*\*(.+?)\*\*', notes_content)
    if cpt_match:
        notes['cpt_codes'] = cpt_match.group(1).strip()

    # Extract contraindications/safety notes
    contraindications = []
    for line in notes_content.split('\n'):
        line = line.strip()
        if line.startswith('-') and not line.startswith('- CPT'):
            contraindications.append(line[1:].strip())

    if contraindications:
        notes['contraindications'] = contraindications

    # Extract frequency guidance
    freq_match = re.search(r'Frequency:\s*(.+)', notes_content)
    if freq_match:
        notes['frequency_guidance'] = freq_match.group(1).strip()

    return notes


def generate_protocol_json(protocol: Dict[str, Any], output_dir: Path, exercise_id_start: int = 1) -> Dict[str, Any]:
    """Generate individual protocol JSON file."""

    protocol_name = protocol['protocol_name']
    source_file = protocol['source_file']

    # Extract protocol reference number from filename (e.g., "ref8" from "ref8-rehab-neck-pain.txt")
    ref_match = re.match(r'ref(\d+)-', source_file)
    ref_number = ref_match.group(1) if ref_match else "unknown"

    exercises = []
    exercise_id_counter = exercise_id_start

    for phase in protocol['phases']:
        phase_name = phase['name']
        phase_classification = phase['classification']

        for exercise in phase['exercises']:

            # Generate globally unique exercise ID using UUID
            exercise_id = str(uuid.uuid4())
            exercise_id_counter += 1

            # Map to BaseExercise JSON schema
            exercise_json = {
                "exerciseID": exercise_id,
                "name": exercise['name'],
                "category": categorize_exercise(exercise['name'], protocol_name),
                "purpose": exercise.get('purpose', ''),
                "instructions": exercise.get('instructions', []),
                "cuesToAvoid": [],
                "sourceFile": protocol['source_file'],
                "sourceProtocol": protocol_name,
                "indicationsKeywords": generate_indication_keywords(protocol_name, phase_name, exercise['name']),
                "contraindicationsKeywords": extract_contraindication_keywords(protocol.get('notes', {})),
                "clinicalReasoningNotes": exercise.get('purpose', ''),
                "defaultSets": exercise.get('sets', ''),
                "defaultReps": exercise.get('reps', ''),
                "defaultHold": '',
                "defaultFrequency": exercise.get('frequency', ''),
                "defaultDuration": exercise.get('duration', ''),
                "bodyRegions": extract_body_regions(protocol_name),
                "positions": extract_positions(exercise['name'], exercise.get('instructions', [])),
                "equipmentNeeded": extract_equipment(exercise['name'], exercise.get('instructions', [])),
                "movementPlanes": [],
                "difficulty": estimate_difficulty(phase_classification, exercise['name']),
                "loadLevel": estimate_load_level(exercise['name'], exercise.get('instructions', [])),
                "conditionClassifications": [phase_classification],
                "progressionIDs": [],
                "regressionIDs": [],
                "synergisticExerciseIDs": [],
                "outcomeMetrics": generate_outcome_metrics(protocol_name),
                "imageURLs": [],
                "videoURL": None
            }

            exercises.append(exercise_json)

    # Create protocol JSON
    protocol_json = {
        "protocol_ref": f"ref{ref_number}",
        "protocol_name": protocol_name,
        "source_file": source_file,
        "version": "1.0.0",
        "last_updated": datetime.now().isoformat(),
        "schema_version": "1.0",
        "phases": len(protocol['phases']),
        "total_exercises": len(exercises),
        "exercises": exercises
    }

    # Write to individual protocol file
    output_filename = source_file.replace('.txt', '.json')
    output_path = output_dir / output_filename
    output_path.write_text(json.dumps(protocol_json, indent=2, ensure_ascii=False))

    return {
        "protocol_ref": f"ref{ref_number}",
        "protocol_name": protocol_name,
        "source_file": source_file,
        "output_file": output_filename,
        "exercise_count": len(exercises),
        "phases": len(protocol['phases'])
    }


def categorize_exercise(name: str, protocol_name: str) -> str:
    """Determine exercise category from name and protocol."""
    name_lower = name.lower()
    protocol_lower = protocol_name.lower()

    # Vestibular/Balance
    if any(kw in name_lower for kw in ['balance', 'stance', 'romberg', 'tandem', 'gaze', 'vor', 'tracking', 'saccade']):
        return 'Balance'
    if any(kw in protocol_lower for kw in ['vestibular', 'vertigo', 'bppv']):
        return 'Vestibular'

    # ROM
    if any(kw in name_lower for kw in ['stretch', 'rom', 'range', 'alphabet', 'circle', 'flex']):
        return 'ROM'

    # Strengthening
    if any(kw in name_lower for kw in ['strengthen', 'resistance', 'theraband', 'weight', 'raise']):
        return 'Strengthening'

    # Plyometric
    if any(kw in name_lower for kw in ['jump', 'hop', 'plyometric']):
        return 'Plyometric'

    return 'Functional'


def generate_indication_keywords(protocol_name: str, phase: str, exercise_name: str) -> List[str]:
    """Generate AI search keywords from protocol, phase, and exercise."""
    keywords = []

    # Protocol name keywords
    if 'vestibular' in protocol_name.lower():
        keywords.extend(['vestibular dysfunction', 'vertigo', 'dizziness'])
    if 'balance' in protocol_name.lower():
        keywords.extend(['balance disorder', 'postural instability'])
    if 'bppv' in protocol_name.lower():
        keywords.append('bppv')

    # Phase keywords
    keywords.append(phase.lower())

    # Exercise-specific keywords
    exercise_lower = exercise_name.lower()
    if 'epley' in exercise_lower:
        keywords.extend(['posterior canal bppv', 'canalith repositioning'])
    if 'gaze' in exercise_lower or 'vor' in exercise_lower:
        keywords.extend(['gaze instability', 'visual vestibular mismatch'])
    if 'balance' in exercise_lower or 'stance' in exercise_lower:
        keywords.extend(['balance training', 'fall prevention'])

    return list(set(keywords))  # Remove duplicates


def extract_contraindication_keywords(notes: Dict[str, Any]) -> List[str]:
    """Extract contraindication keywords from notes section."""
    contraindications = notes.get('contraindications', [])
    keywords = []

    for item in contraindications:
        item_lower = item.lower()
        if 'vertigo' in item_lower or 'dizziness' in item_lower:
            keywords.append('severe active vertigo')
        if 'vision' in item_lower:
            keywords.append('double vision')
        if 'nausea' in item_lower:
            keywords.append('severe nausea')

    return keywords


def extract_body_regions(protocol_name: str) -> List[str]:
    """Extract body regions from protocol name."""
    regions = []

    protocol_lower = protocol_name.lower()

    if any(kw in protocol_lower for kw in ['vestibular', 'balance', 'vertigo']):
        regions.append('Head/Neck')
    if 'ankle' in protocol_lower:
        regions.append('Ankle')
    if 'knee' in protocol_lower:
        regions.append('Knee')
    if 'shoulder' in protocol_lower:
        regions.append('Shoulder')
    if 'lumbar' in protocol_lower or 'back' in protocol_lower:
        regions.append('Lumbar')

    return regions if regions else ['General']


def extract_positions(name: str, instructions: List[Any]) -> List[str]:
    """Extract exercise positions from name and instructions."""
    positions = []

    # Handle both structured (dict) and legacy (string) instruction formats
    if instructions and isinstance(instructions[0], dict):
        instruction_text = ' '.join([inst.get('instruction', '') for inst in instructions])
    else:
        # Legacy string format
        instruction_text = ' '.join(instructions) if instructions else ''

    all_text = (name + ' ' + instruction_text).lower()

    if any(kw in all_text for kw in ['sit', 'seated', 'sitting']):
        positions.append('Seated')
    if any(kw in all_text for kw in ['stand', 'standing']):
        positions.append('Standing')
    if any(kw in all_text for kw in ['lie', 'lying', 'supine', 'prone']):
        positions.append('Supine')
    if 'side' in all_text and 'lying' in all_text:
        positions.append('Side-lying')

    return positions


def extract_equipment(name: str, instructions: List[Any]) -> List[str]:
    """Extract equipment needed from name and instructions."""
    equipment = []

    # Handle both structured (dict) and legacy (string) instruction formats
    if instructions and isinstance(instructions[0], dict):
        instruction_text = ' '.join([inst.get('instruction', '') for inst in instructions])
    else:
        # Legacy string format
        instruction_text = ' '.join(instructions) if instructions else ''

    all_text = (name + ' ' + instruction_text).lower()

    if 'foam' in all_text or 'pad' in all_text:
        equipment.append('Foam pad')
    if 'pillow' in all_text:
        equipment.append('Pillow')
    if 'theraband' in all_text or 'resistance band' in all_text:
        equipment.append('Resistance band')
    if 'wall' in all_text:
        equipment.append('Wall')

    return equipment if equipment else []


def estimate_difficulty(classification: str, name: str) -> int:
    """Estimate difficulty level (1-5) from phase and exercise name."""

    # Base difficulty from phase
    base_difficulty = {
        'Acute': 1,
        'Subacute': 2,
        'Chronic': 3
    }.get(classification, 2)

    # Adjust based on exercise complexity
    name_lower = name.lower()

    if 'advanced' in name_lower:
        return min(base_difficulty + 2, 5)
    if any(kw in name_lower for kw in ['single leg', 'eyes closed', 'foam', 'x2']):
        return min(base_difficulty + 1, 5)

    return base_difficulty


def estimate_load_level(name: str, instructions: List[Any]) -> str:
    """Estimate load level from exercise name and instructions."""

    # Handle both structured (dict) and legacy (string) instruction formats
    if instructions and isinstance(instructions[0], dict):
        instruction_text = ' '.join([inst.get('instruction', '') for inst in instructions])
    else:
        # Legacy string format
        instruction_text = ' '.join(instructions) if instructions else ''

    all_text = (name + ' ' + instruction_text).lower()

    if any(kw in all_text for kw in ['lying', 'seated', 'sit']):
        return 'Non-Weight Bearing'
    if any(kw in all_text for kw in ['standing', 'walk', 'balance', 'march']):
        return 'Full Weight Bearing'

    return 'Partial Weight Bearing'


def generate_outcome_metrics(protocol_name: str) -> List[str]:
    """Generate outcome metrics based on protocol type."""

    protocol_lower = protocol_name.lower()

    if 'vestibular' in protocol_lower or 'vertigo' in protocol_lower:
        return ['Dizziness reduction', 'Gaze stability improvement', 'Balance improvement']
    if 'balance' in protocol_lower:
        return ['Balance improvement', 'Fall risk reduction']

    return ['Functional improvement']


@click.command()
@click.argument('input_file', type=click.Path(exists=True), required=False)
@click.option('--all', is_flag=True, help='Process all files in source/ directory')
@click.option('--output-dir', '-o', type=click.Path(), default='output/protocols', help='Output directory for protocol JSON files')
@click.option('--merge', is_flag=True, help='Also create merged exercise_library.json with all protocols')
def cli(input_file, all, output_dir, merge):
    """Convert SOAPB_Ref protocol files to individual JSON files (one per protocol)."""

    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    protocols_to_process = []

    if all:
        # Process all .txt files in source/
        source_dir = Path('source')
        if not source_dir.exists():
            click.echo(f"❌ Error: source/ directory not found", err=True)
            return

        # Match both old (SOAPB_*) and new (ref*-rehab-*) naming patterns
        txt_files = list(source_dir.glob('ref*-rehab-*.txt'))
        if not txt_files:
            # Fallback to old naming pattern for backward compatibility
            txt_files = list(source_dir.glob('SOAPB_*.txt'))

        if not txt_files:
            click.echo(f"❌ Error: No protocol files found in source/", err=True)
            return

        click.echo(f"📁 Processing {len(txt_files)} protocol files...")
        for txt_file in sorted(txt_files):
            click.echo(f"   - {txt_file.name}")
            protocol = parse_protocol_file(txt_file)
            protocols_to_process.append(protocol)

    elif input_file:
        # Process single file
        input_path = Path(input_file)
        click.echo(f"📄 Processing {input_path.name}...")
        protocol = parse_protocol_file(input_path)
        protocols_to_process.append(protocol)

    else:
        click.echo("❌ Error: Provide --all or specify an input file", err=True)
        return

    # Generate individual protocol JSON files
    protocol_metadata = []
    total_exercises = 0

    for protocol in protocols_to_process:
        metadata = generate_protocol_json(protocol, output_path)
        protocol_metadata.append(metadata)
        total_exercises += metadata['exercise_count']
        click.echo(f"   ✅ {metadata['output_file']}: {metadata['exercise_count']} exercises, {metadata['phases']} phases")

    # Create index file
    index_path = Path('output') / 'library_index.json'
    index_path.parent.mkdir(parents=True, exist_ok=True)

    index = {
        "version": "1.0.0",
        "last_updated": datetime.now().isoformat(),
        "total_protocols": len(protocol_metadata),
        "total_exercises": total_exercises,
        "protocols": protocol_metadata
    }

    index_path.write_text(json.dumps(index, indent=2, ensure_ascii=False))
    click.echo(f"\n📋 Created index: {index_path}")

    # Optionally create merged file
    if merge:
        merged_path = Path('output') / 'exercise_library_merged.json'
        all_exercises = []

        for protocol_meta in protocol_metadata:
            protocol_file = output_path / protocol_meta['output_file']
            protocol_data = json.loads(protocol_file.read_text())
            all_exercises.extend(protocol_data['exercises'])

        merged = {
            "version": "1.0.0",
            "last_updated": datetime.now().isoformat(),
            "schema_version": "1.0",
            "total_exercises": len(all_exercises),
            "exercises": all_exercises
        }

        merged_path.write_text(json.dumps(merged, indent=2, ensure_ascii=False))
        click.echo(f"📦 Created merged file: {merged_path} ({len(all_exercises)} exercises)")

    # Print summary
    click.echo(f"\n📊 Summary:")
    click.echo(f"   Total protocols: {len(protocol_metadata)}")
    click.echo(f"   Total exercises: {total_exercises}")
    click.echo(f"   Output directory: {output_path}")


if __name__ == '__main__':
    cli()
