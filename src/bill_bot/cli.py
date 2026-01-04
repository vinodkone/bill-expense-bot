"""CLI entry point for bill-expense-bot."""

import typer

app = typer.Typer(
    name="bill-bot",
    help="Download bills from AT&T/Verizon and submit to Expensify",
)


@app.command()
def download(
    carrier: str = typer.Argument(..., help="Carrier to download from: att, verizon, or all"),
):
    """Download bills from a carrier."""
    typer.echo(f"Download from {carrier} - not implemented yet")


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
