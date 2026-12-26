"""Telegram's full TCP transport specialization"""

from miniproto.connection.transport import StreamTransportBase


class TcpFullTransport(StreamTransportBase):
    """TCP framing with per-direction sequence numbers and CRC32, without an initial tag or quick ACKs"""

    transport_mode = "tcp_full"
