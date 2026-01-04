"""CLI entry point for bill-expense-bot."""

from pathlib import Path
import typer

app = typer.Typer(
    name="bill-bot",
    help="Download bills from AT&T/Verizon and submit to Expensify",
)

# Default download directory
DOWNLOAD_DIR = Path("./downloads")


@app.command()
def download(
    carrier: str = typer.Argument(..., help="Carrier to download from: att, verizon, or all"),
):
    """Download bills from a carrier."""
    carrier = carrier.lower()

    if carrier == "att":
        from .carriers.att import download_att_bill
        download_att_bill(DOWNLOAD_DIR)
    elif carrier == "verizon":
        typer.echo("Verizon download - not implemented yet")
    elif carrier == "all":
        from .carriers.att import download_att_bill
        download_att_bill(DOWNLOAD_DIR)
        typer.echo("Verizon download - not implemented yet")
    else:
        typer.echo(f"Unknown carrier: {carrier}. Use: att, verizon, or all")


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
