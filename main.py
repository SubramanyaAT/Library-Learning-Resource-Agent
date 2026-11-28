"""
CLI Entry Point for the Library & Learning Resource Agent.

Starts an interactive Rich terminal session where students can:
- Ask for book recommendations
- Check their fines
- Request fine waivers
- View their audit log
"""

import sys
from rich.console import Console
from rich.prompt import Prompt, IntPrompt
from rich.panel import Panel
from rich.table import Table
from rich import box

from agent import build_agent, LibraryAgent
from memory.session_store import get_student, get_all_students
from utils.display import (
    console,
    print_banner,
    print_student_context,
    print_agent_response,
    print_user_message,
    print_info,
    print_error,
    print_success,
    print_separator,
)


def select_student() -> str:
    """Show a student selection menu and return the chosen student ID."""
    students = get_all_students()

    table = Table(title="👥 Available Students", box=box.ROUNDED, border_style="cyan")
    table.add_column("#", style="bold yellow", width=4)
    table.add_column("Student ID", style="bold white")
    table.add_column("Name", style="cyan")
    table.add_column("Program", style="white")
    table.add_column("Standing", style="white")

    student_ids = list(students.keys())
    for i, sid in enumerate(student_ids, 1):
        s = students[sid]
        standing_color = "green" if s["academic_standing"] == "good" else "red"
        table.add_row(
            str(i),
            sid,
            s["name"],
            s["program"],
            f"[{standing_color}]{s['academic_standing'].capitalize()}[/{standing_color}]",
        )

    console.print(table)
    console.print()

    while True:
        choice = Prompt.ask(
            "[bold cyan]Enter student number or Student ID[/bold cyan]",
            default="1"
        )
        # Allow direct ID entry
        if choice.upper() in students:
            return choice.upper()
        # Allow number selection
        try:
            idx = int(choice) - 1
            if 0 <= idx < len(student_ids):
                return student_ids[idx]
        except ValueError:
            pass
        print_error("Invalid selection. Please try again.")


def show_help():
    """Display available commands."""
    help_text = """
[bold cyan]💡 Example Questions You Can Ask:[/bold cyan]

  📚 [white]Recommend some books for me[/white]
  💰 [white]What are my current fines?[/white]
  🎫 [white]I want to apply for a fine waiver[/white]
  🏥 [white]I had a medical emergency, can my fine be waived?[/white]
  📋 [white]Show me my waiver history / audit log[/white]
  📖 [white]Which books do I currently have checked out?[/white]

[bold yellow]Commands:[/bold yellow]
  [white]help[/white]   — Show this help message
  [white]quit[/white]   — Exit the agent
  [white]switch[/white] — Switch to a different student
"""
    console.print(Panel(help_text, border_style="dim", title="Help", expand=False))


def main():
    """Main CLI loop."""
    print_banner()
    console.print()

    # Student selection
    print_info("Please select a student to begin the session.")
    console.print()
    student_id = select_student()

    student = get_student(student_id)
    if not student:
        print_error(f"Student {student_id} not found in the database.")
        sys.exit(1)

    console.print()
    print_success(f"Session started for {student['name']} ({student_id})")
    console.print()
    print_student_context(student)

    # Build agent
    print_info("Initializing Library Agent (this may take a moment)...")
    try:
        agent: LibraryAgent = build_agent(verbose=False)
    except ValueError as e:
        print_error(str(e))
        sys.exit(1)
    print_success("Agent ready!")
    console.print()

    show_help()
    console.print()

    # Prime the agent with student context
    initial_context = (
        f"The current student is {student['name']} with Student ID {student_id}. "
        f"They are enrolled in {student['program']} (Year {student['year']}). "
        f"Academic standing: {student['academic_standing']}. "
        f"First-time offender: {student['first_time_offender']}."
    )
    agent.invoke(initial_context)

    # Main conversation loop
    while True:
        print_separator()
        try:
            user_input = Prompt.ask("[bold blue]You[/bold blue]").strip()
        except (KeyboardInterrupt, EOFError):
            console.print()
            print_info("Session ended. Goodbye!")
            break

        if not user_input:
            continue

        command = user_input.lower()

        if command in ("quit", "exit", "bye"):
            print_info("Session ended. Goodbye!")
            break

        if command == "help":
            show_help()
            continue

        if command == "switch":
            console.print()
            student_id = select_student()
            student = get_student(student_id)
            if student:
                print_success(f"Switched to {student['name']} ({student_id})")
                print_student_context(student)
                agent = build_agent(verbose=False)
                agent.invoke(
                    f"The current student is now {student['name']} with Student ID {student_id}. "
                    f"They are enrolled in {student['program']} (Year {student['year']}). "
                    f"Academic standing: {student['academic_standing']}."
                )
            continue

        print_user_message(user_input)
        console.print()

        try:
            response = agent.invoke(user_input)
            print_agent_response(response)
        except Exception as e:
            print_error(f"Agent error: {str(e)}")
            console.print("[dim]Please try rephrasing your question.[/dim]")

        console.print()


if __name__ == "__main__":
    main()
