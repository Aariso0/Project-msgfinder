from pathlib import Path

from parsers.whatsapp_parser import WhatsAppParser


def test_whatsapp_parser_reads_basic_export(tmp_path: Path) -> None:
    export = tmp_path / "chat.txt"
    export.write_text("25/05/2026, 19:30 - Rahul: See you soon\n", encoding="utf-8")

    messages = WhatsAppParser().parse(str(export))

    assert len(messages) == 1
    assert messages[0].sender == "Rahul"
    assert messages[0].text == "See you soon"

