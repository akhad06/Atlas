import subprocess
import tempfile
import wave
from pathlib import Path

import config


class VoiceOutput:
    """
    Озвучка ответов Atlas через Piper — офлайн, лёгкий (модель ~60 МБ,
    инференс на CPU), без облака и без тяжёлых зависимостей.

    Голос по умолчанию — женский (irina). Голос можно сменить в config.py
    (VOICE_NAME) или в рантайме через set_voice().
    """

    def __init__(
        self,
        voice_name: str = config.VOICE_NAME,
        voice_dir: Path = config.VOICE_DIR,
        enabled: bool = config.VOICE_ENABLED,
        speed: float = config.VOICE_SPEED,
    ):
        self.voice_dir = voice_dir
        self.enabled = enabled
        self.speed = speed
        self.voice_name = voice_name
        self._voice = None

        if self.enabled:
            self._load_voice(voice_name)

    def _model_path(self, voice_name: str) -> Path:
        return self.voice_dir / f"ru_RU-{voice_name}-medium.onnx"

    def _load_voice(self, voice_name: str) -> None:
        from piper import PiperVoice  # локальный импорт: не нужен, если голос выключен

        model_path = self._model_path(voice_name)

        if not model_path.exists():
            print(
                f"⚠ Файл голоса не найден: {model_path}\n"
                f"  Озвучка отключена. Как скачать голос — см. README_SETUP.md."
            )
            self.enabled = False
            return

        self._voice = PiperVoice.load(str(model_path))
        self.voice_name = voice_name

    def set_voice(self, voice_name: str) -> str:
        """Сменить голос на лету, например: voice.set_voice('ruslan')."""
        model_path = self._model_path(voice_name)

        if not model_path.exists():
            return (
                f"Голос '{voice_name}' не найден в {self.voice_dir}. "
                f"Сначала скачайте .onnx для этого голоса."
            )

        self._load_voice(voice_name)
        self.enabled = True
        return f"Голос переключён на '{voice_name}'."

    def toggle(self, on: bool) -> None:
        self.enabled = on and self._voice is not None

    def speak(self, text: str) -> None:
        if not self.enabled or not self._voice or not text.strip():
            return

        try:
            from piper.config import SynthesisConfig

            syn_config = SynthesisConfig(length_scale=self.speed)

            with tempfile.NamedTemporaryFile(suffix=".wav", delete=True) as tmp:
                with wave.open(tmp.name, "wb") as wav_file:
                    first_chunk = True
                    for chunk in self._voice.synthesize(text, syn_config=syn_config):
                        if first_chunk:
                            wav_file.setnchannels(chunk.sample_channels)
                            wav_file.setsampwidth(chunk.sample_width)
                            wav_file.setframerate(chunk.sample_rate)
                            first_chunk = False
                        wav_file.writeframes(chunk.audio_int16_bytes)

                # aplay — стандартная утилита ALSA на Ubuntu, ничего
                # дополнительного ставить не нужно (пакет alsa-utils).
                subprocess.run(
                    ["aplay", "-q", tmp.name],
                    check=False,
                )

        except Exception as exc:
            print(f"⚠ Ошибка синтеза речи: {exc}")