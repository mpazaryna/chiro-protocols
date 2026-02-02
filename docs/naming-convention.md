# Protocol File Naming Convention

## Standard Format

```
refXX-rehab-[description].txt
```

## Rules

1. **Prefix:** Always `ref` followed by the reference number
2. **Separator:** Use hyphens (`-`) between all parts
3. **Section:** Always include `rehab` after reference number
4. **Description:** Brief, descriptive name for the protocol
5. **Case:** All lowercase
6. **Extension:** Always `.txt`

## Examples

✅ **Correct:**
- `ref8-rehab-neck-pain.txt`
- `ref13-rehab-ankle-sprain.txt`
- `ref31-rehab-vestibular-balance.txt`
- `ref42-rehab-lumbar-disc.txt`

❌ **Incorrect:**
- `SOAPB_Ref31_Rehab_VestibularBalance.txt` (old format, mixed case, underscores)
- `ref8_neck_pain.txt` (missing "rehab", underscores)
- `Ref8-Rehab-Neck-Pain.txt` (capitalized)
- `ref8-neckpain.txt` (missing "rehab", missing hyphens)

## Migration from Old Format

Old format files like `SOAPB_RefXX_Rehab_Something.txt` should be renamed to new format:

```bash
# Old: SOAPB_Ref31_Rehab_VestibularBalance.txt
# New: ref31-rehab-vestibular-balance.txt

mv SOAPB_Ref31_Rehab_VestibularBalance.txt ref31-rehab-vestibular-balance.txt
```

## Why This Format?

1. **Consistency:** Clear, predictable pattern
2. **URL-friendly:** Lowercase with hyphens (can be used in web URLs)
3. **Git-friendly:** Easier to read in diffs and logs
4. **Shorter:** Less verbose than `SOAPB_` prefix
5. **Sortable:** Files sort alphabetically by reference number
6. **Glob-friendly:** Easy to match with `ref*-rehab-*.txt` pattern

## Adding New Protocols

When John provides a new protocol:

1. Export from Google Docs as `.txt`
2. Rename following the convention:
   ```bash
   mv "Downloaded File.txt" source/refXX-rehab-description.txt
   ```
3. Use John's original reference number (RefXX from Google Doc title)
4. Choose short, descriptive name (2-3 words max)
5. Replace spaces with hyphens
6. Convert to lowercase

## Conversion Script Compatibility

The conversion script (`scripts/convert.py`) supports both formats:

- **Primary:** `ref*-rehab-*.txt` (new format)
- **Fallback:** `SOAPB_*.txt` (old format, for backward compatibility)

When using `--all`, the script will process files in this order:
1. First try `ref*-rehab-*.txt`
2. If none found, try `SOAPB_*.txt`
3. If still none, show error
