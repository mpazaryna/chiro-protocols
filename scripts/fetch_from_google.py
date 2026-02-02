#!/usr/bin/env python3
"""
Fetch rehabilitation protocols from Google Docs and save as .txt files

Usage:
    uv run python scripts/fetch_from_google.py --all
    uv run python scripts/fetch_from_google.py --doc-id 1ABC...
"""

import click
import json
from pathlib import Path
from typing import Dict, List, Any
from datetime import datetime

try:
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from googleapiclient.discovery import build
    from googleapiclient.errors import HttpError
    GOOGLE_LIBS_AVAILABLE = True
except ImportError:
    GOOGLE_LIBS_AVAILABLE = False


# If modifying these scopes, delete the file token.json.
SCOPES = ['https://www.googleapis.com/auth/documents.readonly']


def get_credentials() -> Credentials:
    """Get Google API credentials using OAuth2 flow."""
    creds = None
    token_path = Path('credentials/token.json')
    credentials_path = Path('credentials/credentials.json')

    # The file token.json stores the user's access and refresh tokens
    if token_path.exists():
        creds = Credentials.from_authorized_user_file(str(token_path), SCOPES)

    # If there are no (valid) credentials available, let the user log in
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not credentials_path.exists():
                raise FileNotFoundError(
                    f"Missing {credentials_path}. "
                    "Download OAuth credentials from Google Cloud Console."
                )
            flow = InstalledAppFlow.from_client_secrets_file(
                str(credentials_path), SCOPES
            )
            creds = flow.run_local_server(port=0)

        # Save the credentials for the next run
        token_path.parent.mkdir(parents=True, exist_ok=True)
        token_path.write_text(creds.to_json())

    return creds


def fetch_google_doc(doc_id: str, creds: Credentials) -> str:
    """Fetch Google Doc content as plain text."""
    try:
        service = build('docs', 'v1', credentials=creds)

        # Retrieve the documents contents from the Docs service
        document = service.documents().get(documentId=doc_id).execute()

        # Extract plain text from the document
        doc_title = document.get('title', 'Untitled')
        content = extract_text_from_document(document)

        return doc_title, content

    except HttpError as err:
        click.echo(f"❌ Error fetching document {doc_id}: {err}", err=True)
        raise


def extract_text_from_document(document: Dict) -> str:
    """Extract plain text from Google Docs JSON structure."""
    text_content = []

    # Google Docs stores content in a hierarchical structure
    # We need to traverse paragraphs and extract text elements
    for element in document.get('body', {}).get('content', []):
        if 'paragraph' in element:
            paragraph = element['paragraph']
            paragraph_text = []

            for elem in paragraph.get('elements', []):
                if 'textRun' in elem:
                    text_run = elem['textRun']
                    paragraph_text.append(text_run.get('content', ''))

            text_content.append(''.join(paragraph_text))

    return ''.join(text_content)


def load_protocol_manifest() -> Dict[str, Any]:
    """Load the protocol manifest with Google Doc IDs."""
    manifest_path = Path('protocols.json')

    if not manifest_path.exists():
        raise FileNotFoundError(
            f"Missing {manifest_path}. "
            "Create this file with your Google Doc IDs. "
            "See protocols.example.json for template."
        )

    return json.loads(manifest_path.read_text())


def generate_filename(doc_title: str, ref_number: str = None) -> str:
    """Generate standardized filename from document title."""

    # Try to extract ref number from title
    # e.g., "SOAPB Reference 8: Neck Pain Rehabilitation"
    import re

    if not ref_number:
        ref_match = re.search(r'Reference\s+(\d+)', doc_title, re.IGNORECASE)
        if ref_match:
            ref_number = ref_match.group(1)

    if not ref_number:
        click.echo(f"⚠️  Warning: Could not determine ref number from '{doc_title}'", err=True)
        ref_number = "unknown"

    # Extract description from title
    # e.g., "Neck Pain Rehabilitation" from "SOAPB Reference 8: Neck Pain Rehabilitation"
    description = doc_title.lower()

    # Remove common prefixes
    for prefix in ['soapb reference', 'soapb ref', 'reference', 'ref']:
        description = re.sub(rf'{prefix}\s*\d+\s*:?\s*', '', description, flags=re.IGNORECASE)

    # Clean up: remove special chars, convert spaces to hyphens
    description = re.sub(r'[^\w\s-]', '', description)
    description = re.sub(r'[-\s]+', '-', description)
    description = description.strip('-')

    # Shorten if needed
    if len(description) > 40:
        description = description[:40].rstrip('-')

    return f"ref{ref_number}-rehab-{description}.txt"


@click.command()
@click.option('--all', is_flag=True, help='Fetch all protocols from protocols.json')
@click.option('--doc-id', help='Fetch single Google Doc by ID')
@click.option('--ref', help='Ref number (e.g., "8" for ref8)')
def cli(all, doc_id, ref):
    """Fetch rehabilitation protocols from Google Docs."""

    if not GOOGLE_LIBS_AVAILABLE:
        click.echo("❌ Error: Google API libraries not installed", err=True)
        click.echo("\nInstall with:", err=True)
        click.echo("  uv add google-auth-oauthlib google-auth-httplib2 google-api-python-client", err=True)
        return

    # Get credentials
    try:
        creds = get_credentials()
    except FileNotFoundError as e:
        click.echo(f"❌ {e}", err=True)
        click.echo("\nSetup instructions:", err=True)
        click.echo("1. Go to https://console.cloud.google.com/", err=True)
        click.echo("2. Create/select a project", err=True)
        click.echo("3. Enable Google Docs API", err=True)
        click.echo("4. Create OAuth 2.0 credentials (Desktop app)", err=True)
        click.echo("5. Download credentials.json → johndocs/credentials/credentials.json", err=True)
        return

    source_dir = Path('source')
    source_dir.mkdir(exist_ok=True)

    protocols_to_fetch = []

    if all:
        # Load manifest
        try:
            manifest = load_protocol_manifest()
            protocols_to_fetch = manifest.get('protocols', [])
            click.echo(f"📁 Fetching {len(protocols_to_fetch)} protocols from Google Docs...")
        except FileNotFoundError as e:
            click.echo(f"❌ {e}", err=True)
            return

    elif doc_id:
        # Fetch single doc
        protocols_to_fetch = [{
            'doc_id': doc_id,
            'ref': ref
        }]
        click.echo(f"📄 Fetching single document: {doc_id}")

    else:
        click.echo("❌ Error: Provide --all or --doc-id", err=True)
        return

    # Fetch each protocol
    fetched_count = 0
    for protocol in protocols_to_fetch:
        doc_id = protocol['doc_id']
        ref_number = protocol.get('ref', '')

        try:
            doc_title, content = fetch_google_doc(doc_id, creds)

            # Generate filename
            filename = generate_filename(doc_title, ref_number)
            output_path = source_dir / filename

            # Save to file
            output_path.write_text(content, encoding='utf-8')

            click.echo(f"   ✅ {filename} ({len(content)} bytes)")
            fetched_count += 1

        except Exception as e:
            click.echo(f"   ❌ Failed to fetch {doc_id}: {e}", err=True)
            continue

    click.echo(f"\n📊 Summary:")
    click.echo(f"   Fetched: {fetched_count} protocols")
    click.echo(f"   Output: {source_dir}")
    click.echo(f"\n💡 Next step:")
    click.echo(f"   uv run python scripts/convert.py --all")


if __name__ == '__main__':
    cli()
