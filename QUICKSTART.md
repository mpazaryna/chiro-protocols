# JohnDocs Quick Start

## For You (Developer)

### When John Sends a New Protocol

**1. Save the file with proper naming:**
```bash
# John sends: "Ankle Sprain Protocol.txt"
# You rename and save as:
cp ~/Downloads/"Ankle Sprain Protocol.txt" source/ref13-rehab-ankle-sprain.txt
```

**2. Regenerate the exercise library:**
```bash
cd johndocs
uv run python scripts/convert.py --all
```

**3. Check the output:**
```bash
# View index
cat output/library_index.json

# View specific protocol
cat output/protocols/ref13-rehab-ankle-sprain.json | python3 -m json.tool | less

# Count exercises in a protocol
cat output/protocols/ref8-rehab-neck-pain.json | python3 -c "import sys,json; print(json.load(sys.stdin)['total_exercises'], 'exercises')"
```

**4. Commit:**
```bash
git add source/ output/
git commit -m "Add ankle sprain rehabilitation protocol (ref13)"
```

---

## For John (Clinical Partner)

### How to Export a Protocol from Google Docs

**1. Open your protocol in Google Docs**

**2. Click File → Download → Plain Text (.txt)**

**3. Send the file to developer with the reference number**
- Example: "This is Ref 13 - Ankle Sprain protocol"

**4. That's it!**
- No formatting needed
- The tool handles conversion automatically
- Your Google Doc is the single source of truth

### Editing Existing Protocols

**1. Edit the Google Doc** (not the .txt file)

**2. Re-export as plain text**

**3. Send updated file to developer** with note:
- "Updated Ref 13 - added two exercises to Phase 2"

**4. Developer will re-run conversion**
- Replaces old exercises with new ones
- Updates version number
- Preserves all relationships

---

## Commands Reference

```bash
# Convert all protocols (generates individual JSON files)
uv run python scripts/convert.py --all

# Convert all + create merged file
uv run python scripts/convert.py --all --merge

# Convert single protocol
uv run python scripts/convert.py source/ref8-rehab-neck-pain.txt

# View index
cat output/library_index.json | python3 -m json.tool

# View specific protocol
cat output/protocols/ref8-rehab-neck-pain.json | python3 -m json.tool

# Count total exercises across all protocols
cat output/library_index.json | python3 -c "import sys,json; print(json.load(sys.stdin)['total_exercises'], 'total exercises')"

# List all protocol files
ls -lh output/protocols/
```

---

## File Naming Pattern

```
refXX-rehab-description.txt
```

Examples:
- `ref8-rehab-neck-pain.txt`
- `ref13-rehab-ankle-sprain.txt`
- `ref31-rehab-vestibular-balance.txt`

See `docs/naming-convention.md` for full details.

---

## Troubleshooting

**"No protocol files found"**
- Check files are in `source/` directory
- Check files match `ref*-rehab-*.txt` pattern
- Check file extension is `.txt` (not `.text`)

**"Failed to parse protocol"**
- Verify Google Doc export is plain text
- Check for special characters or encoding issues
- Compare to working examples in `source/`

**"Missing exercises"**
- Verify exercises are numbered (1., 2., 3., etc.)
- Verify exercise names are in **bold** (`**Name**`)
- Check phase headers match pattern: `## Phase X: Name`

---

## Current Status

✅ **2 protocols processed**
✅ **35 exercises extracted**
✅ **Fully functional tool**

Ready to scale to 50+ protocols.
