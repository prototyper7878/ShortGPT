import argparse
import os
from shortGPT.audio.edge_voice_module import EdgeTTSVoiceModule
from shortGPT.config.api_db import ApiKeyManager
from shortGPT.config.languages import Language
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

    engine = FactsShortEngine(
        voice_module,
        args.topic,
        args.bg_video,
        args.bg_music,
        Language.ENGLISH,
        args.watermark,
    )

    for step_status in engine.make_short():
        print(step_status)

    print("Output video:", engine.get_video_output_path())


if __name__ == "__main__":
    main()
    
