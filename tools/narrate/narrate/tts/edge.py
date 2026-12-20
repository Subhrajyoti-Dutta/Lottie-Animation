"""Microsoft Edge read-aloud voices via the edge-tts package (free).

Licence: the free Edge endpoint is meant for the Edge browser and has no
commercial licence. For monetised videos use Azure Speech (same Brian voice,
paid, commercial licence) or another licensed backend.

Output format: edge-tts hardcodes ``audio-24khz-48kbitrate-mono-mp3`` inside
the websocket request. We patch the outgoing request so the configured format
(by default ``audio-24khz-96kbitrate-mono-mp3``, the best the free endpoint
accepts) is used instead, and fix edge-tts's bitrate constant so its timing
offsets stay right.
"""

from __future__ import annotations

import asyncio
import os
import re
from pathlib import Path

from .base import TTSBackend, WordMark

EDGE_DEFAULT_FORMAT = "audio-24khz-48kbitrate-mono-mp3"
TICKS = 10_000_000

_patched_format: str | None = None
_format_seen = False


def _install_patch(output_format: str) -> None:
    """Rewrite edge-tts's speech.config message to ask for ``output_format``."""
    global _patched_format
    import aiohttp
    import edge_tts.communicate as communicate

    m = re.search(r"(\d+)kbitrate", output_format)
    if m and hasattr(communicate, "MP3_BITRATE_BPS"):
        communicate.MP3_BITRATE_BPS = int(m.group(1)) * 1000

    # Respect a custom CA bundle (corporate proxies) in addition to certifi.
    cafile = os.environ.get("SSL_CERT_FILE")
    ssl_ctx = getattr(communicate, "SSL_CTX", None)
    if cafile and ssl_ctx is not None and os.path.isfile(cafile):
        ssl_ctx.load_verify_locations(cafile)

    if _patched_format is None:
        original = aiohttp.ClientWebSocketResponse.send_str

        async def send_str(self, data, *args, **kwargs):  # type: ignore[no-untyped-def]
            global _format_seen
            if isinstance(data, str) and "Path:speech.config" in data:
                if EDGE_DEFAULT_FORMAT in data or (_patched_format or "") in data:
                    _format_seen = True
                data = data.replace(EDGE_DEFAULT_FORMAT, _patched_format or EDGE_DEFAULT_FORMAT)
            return await original(self, data, *args, **kwargs)

        aiohttp.ClientWebSocketResponse.send_str = send_str  # type: ignore[method-assign]
    _patched_format = output_format


class EdgeBackend(TTSBackend):
    name = "edge"
    extension = ".mp3"
    commercial_use = False

    def __init__(self, cfg: dict):
        super().__init__(cfg)
        try:
            import edge_tts  # noqa: F401
        except ImportError as e:  # pragma: no cover
            raise RuntimeError("edge-tts is not installed: pip install edge-tts") from e
        _install_patch(cfg["output_format"])

    def cache_key(self) -> str:
        c = self.cfg
        return f"edge|{c['voice']}|{c['rate']}|{c['pitch']}|{c['volume']}|{c['output_format']}"

    def licence_note(self) -> str:
        return ("Edge TTS (free endpoint) has no commercial licence. For monetised "
                "videos use Azure Speech's paid tier (same en-US-BrianNeural voice).")

    async def synthesize(self, text: str, out_path: Path) -> list[WordMark]:
        import edge_tts

        comm = edge_tts.Communicate(
            text, self.cfg["voice"], rate=self.cfg["rate"], pitch=self.cfg["pitch"],
            volume=self.cfg["volume"], boundary="WordBoundary",
        )
        marks: list[WordMark] = []
        tmp = out_path.with_suffix(out_path.suffix + ".part")
        with open(tmp, "wb") as f:
            async for chunk in comm.stream():
                if chunk["type"] == "audio":
                    f.write(chunk["data"])
                elif chunk["type"] == "WordBoundary":
                    start = chunk["offset"] / TICKS
                    marks.append(WordMark(chunk["text"], start, start + chunk["duration"] / TICKS))
        if not _format_seen and self.cfg["output_format"] != EDGE_DEFAULT_FORMAT:
            tmp.unlink(missing_ok=True)
            raise RuntimeError(
                "Could not patch edge-tts's output format (the package may have "
                "changed). Pin edge-tts==7.4.2 or update narrate/tts/edge.py.")
        if tmp.stat().st_size == 0:
            tmp.unlink(missing_ok=True)
            raise RuntimeError("Edge TTS returned no audio")
        tmp.replace(out_path)
        return marks


async def list_voices(locale_prefix: str = "en-") -> list[str]:
    import edge_tts

    voices = await edge_tts.list_voices()
    return sorted(v["ShortName"] for v in voices if v["Locale"].startswith(locale_prefix))


if __name__ == "__main__":  # pragma: no cover
    print("\n".join(asyncio.run(list_voices())))
