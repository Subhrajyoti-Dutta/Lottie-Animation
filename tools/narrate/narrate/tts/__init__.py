"""TTS backends. Add a new one by subclassing TTSBackend and registering it."""

from __future__ import annotations

from .base import TTSBackend, WordMark

_REGISTRY: dict[str, str] = {
    # name -> "module:Class" (imported lazily so optional deps stay optional)
    "edge": "narrate.tts.edge:EdgeBackend",
}


def register(name: str, target: str) -> None:
    _REGISTRY[name] = target


def available() -> list[str]:
    return sorted(_REGISTRY)


def get_backend(name: str, cfg: dict) -> TTSBackend:
    if name not in _REGISTRY:
        raise ValueError(f"Unknown TTS backend {name!r}. Available: {', '.join(available())}")
    module_name, cls_name = _REGISTRY[name].split(":")
    import importlib

    cls = getattr(importlib.import_module(module_name), cls_name)
    return cls(cfg)


__all__ = ["TTSBackend", "WordMark", "get_backend", "register", "available"]
