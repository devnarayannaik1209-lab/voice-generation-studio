from abc import ABC, abstractmethod


class VoiceProvider(ABC):
    @abstractmethod
    def clone_voice(self, audio_bytes: bytes, consent_confirmation: str) -> str:
        """Register a voice and return a provider-specific voice ID."""

    @abstractmethod
    def synthesize(self, voice_id: str, text: str) -> bytes:
        """Synthesize speech for a registered voice."""
