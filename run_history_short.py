import argparse
import os
from shortGPT.audio.edge_voice_module import EdgeTTSVoiceModule
from shortGPT.config.api_db import ApiKeyManager
from shortGPT.config.languages import Language
from shortGPT.database.content_data_manager import ContentDataManager
from shortGPT.engine.facts_short_engine import FactsShortEngine


def configure_keys_from_env() -> None:
    env_map = {
        "GEMINI_API_KEY": "GEMINI_API_KEY",
        "OPENAI_API_KEY": "OPENAI_API_KEY",
        "PEXELS_API_KEY": "PEXELS_API_KEY",
        "ELEVENLABS_API_KEY": "ELEVENLABS_API_KEY",
    }
    for env_var, db_key in env_map.items():
        val = os.getenv(env_var)
        if val:
            ApiKeyManager.set_api_key(db_key, val)


def build_data_manager(short_type: str = "facts_shorts"):
    for kwargs in (
        {"short_type": short_type},
        {"db_name": short_type},
        {},
    ):
        try:
            return ContentDataManager(**kwargs)
        except TypeError:
            continue
    return None


def main() -> None:
    parser = argparse.ArgumentParser(description="Headless History Shorts generator")
    parser.add_argument(
        "--topic",
        default="Forgotten turning points in ancient history",
        help="History topic or niche prompt",
    )
    parser.add_argument(
        "--voice",
        default="en-US-ChristopherNeural",
        help="Edge-TTS voice name",
    )
    parser.add_argument(
        "--bg-video",
        default="",
        help="Background video name registered in AssetDatabase or path",
    )
    parser.add_argument(
        "--bg-music",
        default="",
        help="Background music name registered in AssetDatabase or path",
    )
    parser.add_argument(
        "--watermark",
        default="",
        help="Optional watermark text",
    )
    args = parser.parse_args()

    configure_keys_from_env()

    voice_module = EdgeTTSVoiceModule(args.voice)
    data_manager = build_data_manager("facts_shorts")

    try:
        engine = FactsShortEngine(
            voice_module,
            args.topic,
            args.bg_video,
            args.bg_music,
            Language.ENGLISH,
            args.watermark,
            dataManager=data_manager,
        )
    except TypeError:
        engine = FactsShortEngine(
            voice_module,
            args.topic,
            args.bg_video,
            args.bg_music,
            Language.ENGLISH,
            args.watermark,
        )
        if getattr(engine, "dataManager", None) is None and data_manager is not None:
            engine.dataManager = data_manager
            engine.id = str(engine.dataManager._getId())

    for step_status in engine.make_short():
        print(step_status)

    print("Output video:", engine.get_video_output_path())


if __name__ == "__main__":
    main()
    
