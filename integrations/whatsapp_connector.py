"""WhatsApp connector placeholder."""

from integrations.base_connector import BaseConnector, OutgoingMessage


class WhatsAppConnector(BaseConnector):
    """Bridge point for a future whatsapp-web.js process."""

    def send_message(self, message: OutgoingMessage) -> None:
        raise NotImplementedError("WhatsApp send bridge is not implemented yet.")

    def fetch_messages(self) -> list[dict]:
        return []

