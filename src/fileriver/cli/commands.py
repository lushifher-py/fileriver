import textwrap
import click
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.table import Table
from rich.text import Text


class RiverCommand(click.Command):
    """custom command object for fileriver"""

    def get_usage(self, ctx: click.Context) -> Text:
        usageText = Text("Usage: ", "bold yellow")
        uasgePath = Text(f"{ctx.command_path} [OPTIONS] ", style="bold white")

        params = self.get_params(ctx)
        arguementList = []
        for param in params:
            if isinstance(param, click.Argument):
                arguementList.append(param)

        argsText = Text()
        for args in arguementList:
            textToken = f"{args.human_readable_name} "
            argsText.append(textToken, style="green")

        return usageText + uasgePath + argsText

    def get_help(self, ctx: click.Context) -> str:
        console = Console(force_terminal=True)

        with console.capture() as capture:
            # USAGE rich renderer
            usage = self.get_usage(ctx)
            console.print(usage)
            console.print()

            # help rich renderer
            if self.help:
                cleanHelp = textwrap.dedent(self.help).strip()
                console.print(Panel(Markdown(cleanHelp), border_style="cyan"))

            # params rich rendered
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

        return capture.get()
