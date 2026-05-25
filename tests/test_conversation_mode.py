from conversation_mode.allowlist import is_allowed
from conversation_mode.command_parser import parse_reply_command


def test_reply_command_parser() -> None:
    command = parse_reply_command("Reply to Rahul saying I will be there by 7")

    assert command is not None
    assert command.contact == "Rahul"
    assert command.message == "I will be there by 7"


def test_allowlist_is_case_insensitive() -> None:
    assert is_allowed("Rahul", {"rahul"})

