# Google Docs API Setup Guide

## Overview

Automatically fetch John's rehabilitation protocols from Google Docs without manual downloads.

## One-Time Setup

### Step 1: Enable Google Docs API

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing: **"ChiroProtocols"**
3. Enable the **Google Docs API**:
   - Navigate to **"APIs & Services" → "Library"**
   - Search for **"Google Docs API"**
   - Click **"Enable"**

### Step 2: Create OAuth Credentials

1. Go to **"APIs & Services" → "Credentials"**
2. Click **"Create Credentials" → "OAuth client ID"**
3. If prompted, configure OAuth consent screen:
   - User Type: **External**
   - App name: **ChiroProtocols Fetcher**
   - User support email: Your email
   - Developer contact: Your email
   - Scopes: Leave default
   - Test users: Add your email
4. Create OAuth client ID:
   - Application type: **Desktop app**
   - Name: **ChiroProtocols Desktop**
5. Click **"Download JSON"**
6. Save as: `johndocs/credentials/credentials.json`

### Step 3: Create Protocol Manifest

1. Copy the example manifest:
   ```bash
   cd johndocs
   cp protocols.example.json protocols.json
   ```

2. Get Google Doc IDs from John's shared documents:
   ```
   URL: https://docs.google.com/document/d/1ABC123xyz.../edit
   Doc ID: 1ABC123xyz...
   ```

3. Edit `protocols.json`:
   ```json
   {
     "version": "1.0.0",
     "protocols": [
       {
         "ref": "8",
         "name": "Cervical / Neck Pain Rehabilitation",
         "doc_id": "1ABC123xyz..."
       },
       {
         "ref": "13",
         "name": "Ankle Sprain Rehabilitation",
         "doc_id": "1DEF456uvw..."
       }
     ]
   }
   ```

### Step 4: First Authentication

```bash
cd johndocs
uv run python scripts/fetch_from_google.py --all
```

**What happens:**
1. Opens browser for Google authentication
2. Asks you to authorize the app
3. Saves credentials to `credentials/token.json`
4. Fetches all protocols from Google Docs
5. Saves as `.txt` files in `source/`

**Future runs:** Uses saved token, no browser required (until token expires).

## Directory Structure

```
johndocs/
├── credentials/              # Google API credentials (gitignored)
│   ├── credentials.json      # OAuth client secret (from Google Cloud)
│   └── token.json            # Saved access token (auto-generated)
├── protocols.json            # Manifest with Google Doc IDs
├── source/                   # Fetched .txt files
│   ├── ref8-rehab-neck-pain.txt
│   └── ref31-rehab-vestibular-balance.txt
└── scripts/
    ├── fetch_from_google.py  # Fetch from Google Docs
    └── convert.py            # Convert to JSON
```

## Usage

### Fetch All Protocols

```bash
cd johndocs
uv run python scripts/fetch_from_google.py --all
```

**Output:**
```
📁 Fetching 14 protocols from Google Docs...
   ✅ ref8-rehab-neck-pain.txt (3556 bytes)
   ✅ ref13-rehab-ankle-sprain.txt (4234 bytes)
   ✅ ref31-rehab-vestibular-balance.txt (4125 bytes)
   ...

📊 Summary:
   Fetched: 14 protocols
   Output: source/

💡 Next step:
   uv run python scripts/convert.py --all
```

### Fetch Single Document

```bash
uv run python scripts/fetch_from_google.py --doc-id 1ABC123xyz... --ref 8
```

### Complete Workflow (Google Docs → JSON)

```bash
# Fetch latest from Google Docs
uv run python scripts/fetch_from_google.py --all

# Convert to JSON protocols
uv run python scripts/convert.py --all

# Check output
cat output/library_index.json
```

## Workflow Automation

### Option 1: Manual Workflow

**When John updates a protocol:**
1. You run: `uv run python scripts/fetch_from_google.py --all`
2. Updated protocols download to `source/`
3. You run: `uv run python scripts/convert.py --all`
4. Commit changes to git

### Option 2: Automated Script

Create `update_protocols.sh`:
```bash
#!/bin/bash
# Fetch latest protocols from Google Docs and convert to JSON

cd "$(dirname "$0")"

echo "📥 Fetching protocols from Google Docs..."
uv run python scripts/fetch_from_google.py --all

if [ $? -eq 0 ]; then
    echo ""
    echo "🔄 Converting to JSON..."
    uv run python scripts/convert.py --all

    if [ $? -eq 0 ]; then
        echo ""
        echo "✅ Update complete!"
        echo ""
        echo "📋 Git status:"
        git status --short source/ output/
        echo ""
        echo "💡 Review changes and commit:"
        echo "   git add source/ output/"
        echo "   git commit -m 'Update protocols from Google Docs'"
    fi
fi
```

**Usage:**
```bash
chmod +x update_protocols.sh
./update_protocols.sh
```

### Option 3: Scheduled Updates (Future)

```bash
# Cron job - daily at 2am
0 2 * * * cd /path/to/johndocs && ./update_protocols.sh
```

## Security & Privacy

### Credentials Storage

**DO NOT commit to git:**
- `credentials/credentials.json` - OAuth client secret
- `credentials/token.json` - Access token
- `protocols.json` - Contains Google Doc IDs (may be sensitive)

**Already in .gitignore:**
```
credentials/
protocols.json
```

### Sharing with Team

**Safe to share:**
- ✅ `protocols.example.json` - Template
- ✅ `docs/google-docs-setup.md` - Setup instructions

**Never share:**
- ❌ `credentials/credentials.json` - OAuth secret
- ❌ `credentials/token.json` - Access token
- ❌ `protocols.json` - May contain sensitive doc IDs

**Team setup:**
1. Each developer creates their own OAuth credentials
2. Each developer creates their own `protocols.json`
3. John shares Google Docs with each team member

### Token Expiration

**Access tokens expire after ~1 hour.**

**Refresh tokens last longer (weeks/months).**

**What happens when token expires:**
1. Script attempts to refresh automatically
2. If refresh fails, browser opens for re-authentication
3. New token saved to `credentials/token.json`

**To force re-authentication:**
```bash
rm credentials/token.json
uv run python scripts/fetch_from_google.py --all
```

## Troubleshooting

### Error: "Missing credentials/credentials.json"

**Solution:**
1. Complete Step 2 (Create OAuth Credentials)
2. Download JSON from Google Cloud Console
3. Save to `johndocs/credentials/credentials.json`

### Error: "Missing protocols.json"

**Solution:**
```bash
cp protocols.example.json protocols.json
# Edit protocols.json with real Google Doc IDs
```

### Error: "The caller does not have permission"

**Solution:**
1. Check that John has shared the Google Doc with you
2. Verify you're using the correct Google account
3. Re-authenticate: `rm credentials/token.json`

### Error: "API has not been used in project"

**Solution:**
1. Go to Google Cloud Console
2. Enable Google Docs API for your project
3. Wait 1-2 minutes for propagation
4. Try again

### Document Fetches Empty Content

**Possible causes:**
- Document is empty
- Permissions issue (can view but API can't read)
- Document contains only images/drawings

**Solution:**
Check the Google Doc contains actual text content.

## Comparison: Manual vs API

### Manual Download

**Steps:**
1. Open Google Doc in browser
2. File → Download → Plain Text (.txt)
3. Rename file to `refXX-rehab-description.txt`
4. Copy to `johndocs/source/`
5. Repeat for 14 documents

**Time:** ~15 minutes for 14 protocols

**Error-prone:** Naming, formatting, missing updates

### API Fetch

**Steps:**
1. `uv run python scripts/fetch_from_google.py --all`

**Time:** ~30 seconds for 14 protocols

**Reliable:** Consistent naming, complete content, batch updates

## Benefits of API Approach

✅ **One command** - Fetch all 14 protocols instantly
✅ **Always current** - Get latest version from John
✅ **Consistent naming** - Auto-generated ref numbers
✅ **No manual work** - Eliminates copy/paste errors
✅ **Automation** - Can schedule daily updates
✅ **Git-friendly** - Only changed protocols show in diff
✅ **Scalable** - Works with 100+ protocols

## John's Workflow (Unchanged)

**John doesn't need to do anything different:**
1. John edits Google Doc as usual
2. Google Drive auto-saves
3. You run fetch script when ready
4. Latest version downloads automatically

**No export, no downloads, no emails with attachments.**

## Limitations

**What Google Docs API provides:**
- ✅ Plain text content
- ✅ Paragraph structure
- ✅ Bullet points
- ✅ Numbered lists

**What it doesn't preserve:**
- ❌ Bold/italic formatting
- ❌ Font sizes
- ❌ Images
- ❌ Tables (limited support)
- ❌ Comments

**For our use case:** Plain text with structure is perfect.

## Alternative: Google Drive File Export

**Simpler but less flexible:**

```python
# Export as plain text via Drive API
service = build('drive', 'v3', credentials=creds)
request = service.files().export_media(
    fileId=doc_id,
    mimeType='text/plain'
)
content = request.execute().decode('utf-8')
```

**Pros:**
- Simpler API
- One-step export

**Cons:**
- Less control over formatting
- Can't extract metadata
- Limited to export formats

**Recommendation:** Use Docs API (current implementation) for full control.

## Next Steps

1. Complete Google Cloud setup (Steps 1-2)
2. Get Google Doc IDs from John's shared docs
3. Create `protocols.json` with doc IDs
4. Run first fetch: `uv run python scripts/fetch_from_google.py --all`
5. Verify .txt files in `source/`
6. Convert to JSON: `uv run python scripts/convert.py --all`
7. Celebrate automation! 🎉
