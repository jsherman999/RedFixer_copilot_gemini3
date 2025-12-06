import typer
import asyncio
import sys
import os

# Add backend to path
sys.path.append(os.path.join(os.path.dirname(__file__), '../backend'))

from app.services.scanner import VulnerabilityScanner

app = typer.Typer()

@app.command()
def scan(host: str, cve: str):
    """
    Scan a host for a specific CVE.
    """
    typer.echo(f"Scanning {host} for {cve}...")
    
    scanner = VulnerabilityScanner()
    
    # Run async code
    loop = asyncio.get_event_loop()
    result = loop.run_until_complete(scanner.scan_host(host, cve))
    
    typer.echo("Scan Complete.")
    typer.echo(result)

if __name__ == "__main__":
    app()
