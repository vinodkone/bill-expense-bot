"""CLI entry point for bill-expense-bot."""

from pathlib import Path
import typer

app = typer.Typer(
    name="bill-bot",
    help="Download bills from AT&T and submit to Expensify",
)

# Default download directory
DOWNLOAD_DIR = Path("./downloads")


@app.command()
def download():
    """Download bill from AT&T."""
    from .carriers.att import download_att_bill
    download_att_bill(DOWNLOAD_DIR)


@app.command()
def submit():
    """Submit downloaded bills to Expensify."""
    typer.echo("Submit to Expensify - not implemented yet")


@app.command()
def run():
    """Download all bills and submit to Expensify."""
    typer.echo("Full workflow - not implemented yet")


if __name__ == "__main__":
    app()
