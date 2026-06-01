import sys
import textwrap
import click
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from .commands import RiverCommand


class RiverGroup(click.Group):
    command_class = RiverCommand

    def __init__(self, *args, **kwargs) -> None:
        super().__init__(no_args_is_help=True)

    def get_help(self, ctx: click.Context) -> str:
        console = Console(force_terminal=True)

        with console.capture() as capture:
            # USAGE rich renderer
            usageText = Text("Usage: ", style="bold yellow")
            usagePath = Text(
                f"{ctx.command_path} [OPTIONS] COMMAND [ARGS]...", style="white"
            )
            console.print(usageText + usagePath)
            console.print()

            # help rich renderer
            if self.help:
                cleanHelp = textwrap.dedent(self.help).strip()
                console.print(Panel(Markdown(cleanHelp), border_style="cyan"))

            # options rich renderer
            params = self.get_params(ctx)
            if params:
                optionTable = Table(show_header=False, box=None, padding=(0, 2, 0, 0))
                optionTable.add_column(style="bold green")
                optionTable.add_column(style="dim white")

                for param in params:
                    record = param.get_help_record(ctx)
                    if record:
                        flag, description = record
                        optionTable.add_row(flag, description)

                console.print(Text("Options:", style="bold yellow"))
                console.print(optionTable)
                console.print()

            # commands rich renderer
            commands = self.commands.values()
            if commands:
                cmdTable = Table(show_header=False, box=None, padding=(0, 2, 0, 0))
                cmdTable.add_column(style="bold green")
                cmdTable.add_column(style="dim white")

                for cmd in commands:
                    record = cmd.get_short_help_str()
                    cmdTable.add_row(cmd.name, record)

                console.print(Text("Commands: ", style="bold yellow"))
                console.print(cmdTable)

        return capture.get()

    def get_error_msg(self, err: click.UsageError) -> None:
        console = Console(stderr=True)
        console.print()
        errMsg = err.format_message()

        errorTitle = Text("Error: ", style=" red")
        errorMsg = Text(f"{errMsg}", style="white")
        console.print(Panel(errorTitle + errorMsg, border_style="red"))
        sys.exit(err.exit_code)

    def main(self, *args, **kwargs):
        kwargs.setdefault("standalone_mode", False)
        try:
            return super().main(*args, **kwargs)

        except click.UsageError as err:
            console = Console(stderr=True)

            if err.ctx:
                is_naked_invocation = len(sys.argv[1:]) == 0

                if is_naked_invocation:
                    helpText = err.ctx.command.get_help(err.ctx)
                    click.echo(helpText)
                    sys.exit(0)
                else:
                    console.print()
                    command = err.ctx.command
                    usageText = command.get_usage(err.ctx)
                    console.print(usageText)

                    console.print(
                        Text(
                            f"Try '{err.ctx.command_path} --help' for help",
                            style="green",
                        )
                    )
                    self.get_error_msg(err)
            else:
                self.get_error_msg(err)

        except click.ClickException as err:
            console = Console(stderr=True)
            console.print(
                Panel(
                    Text(err.message, style="bold red"),
                    title="Execution Failure",
                    border_style="red",
                )
            )
            sys.exit(err.exit_code)

        except click.Abort as err:
            console = Console(stderr=True)
            console.print("\n[bold red]Operation cancelled by user.[/bold red]")
            sys.exit(1)
