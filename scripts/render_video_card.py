"""Place source video inside a 3:4 fine-grid card and export an MP4 and cover."""

import argparse
from dataclasses import dataclass, replace
from functools import lru_cache
import json
import math
from pathlib import Path
import re
import shutil
import subprocess
from tempfile import TemporaryDirectory

from PIL import Image, ImageDraw, ImageFont

WIDTH, HEIGHT, FPS = 1080, 1440, 30
LEFT, RIGHT, BOTTOM = 88, 992, 1334
INK, RULE = "#202124", "#c5cad0"
ACCENTS = {"blue": "#002fa7", "orange": "#9c3c00", "darkred": "#8b2435", "yellow": "#202124"}
FONT_PATH = Path(__file__).resolve().parents[1] / "assets" / "NotoSansSC-VF.ttf"

@dataclass(frozen=True)
class Scene:
    video: Path
    start: float
    frames: int
    has_audio: bool
    title: tuple
    footer: tuple
    highlight: str
    tall: bool
    matte: str

    @property
    def duration(self):
        return self.frames / FPS

def run(*args):
    subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y",
                    *map(str, args)], check=True)

@lru_cache
def inspect(path):
    raw = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries",
        "stream=codec_type,duration:stream_disposition=attached_pic:format=duration",
        "-of", "json", str(path)])
    return json.loads(raw)

def find_media(base, value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("媒体路径不能为空")
    path = (base / value).resolve(strict=True)
    if not path.is_file():
        raise ValueError(f"媒体路径不是文件：{path}")
    return path

def seconds(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError("时间请使用数字秒")
    if not math.isfinite(value) or value < 0:
        raise ValueError("时间必须是非负的有限数字")
    return float(value)

def lines(value, minimum, maximum):
    if isinstance(value, str):
        value = [value]
    if not isinstance(value, list) or not minimum <= len(value) <= maximum:
        raise ValueError(f"文字需要 {minimum}–{maximum} 行")
    if any(not isinstance(line, str) or not line.strip() or "\n" in line for line in value):
        raise ValueError("逐行提供非空文字")
    return tuple(line.strip() for line in value)

def scene_text(item):
    title = lines(item["title"], 1, 2)
    if any(len(re.findall(r"[\u3400-\u9fff]", line)) > 9 for line in title):
        raise ValueError("标题每行最多 9 个汉字，请按语义断行或缩短")
    if "columns" in item:
        if "footer" in item or len(item["columns"]) != 2:
            raise ValueError("底部使用 footer 或两栏 columns")
        footer = tuple(lines(column, 1, 2) for column in item["columns"])
    else:
        footer = (lines(item.get("footer", []), 0, 3),)
    highlight = item.get("highlight", title[-1] if len(title) == 2 else "")
    if highlight and highlight not in (*title, *(text for column in footer for text in column)):
        raise ValueError("highlight 必须和某一行文字完全相同")
    return title, footer, highlight

def parse_scene(base, item, default_matte):
    path = find_media(base, item["video"])
    media = inspect(path)
    sources = [stream for stream in media["streams"] if stream["codec_type"] == "video"
               and not stream.get("disposition", {}).get("attached_pic", 0)]
    if not sources:
        raise ValueError(f"找不到视频画面：{path.name}")
    duration_text = sources[0].get("duration")
    if not duration_text or duration_text == "N/A":
        duration_text = media.get("format", {}).get("duration")
    if not duration_text or duration_text == "N/A":
        raise ValueError(f"无法读取视频时长：{path.name}")
    available = float(duration_text)
    start = seconds(item.get("start", 0))
    end = seconds(item.get("end", available))
    if end > available + 0.035 or end <= start:
        raise ValueError(f"截取范围超出视频：{path.name}")
    frames = round((min(end, available) - start) * FPS)
    if frames < 1:
        raise ValueError(f"片段不足一帧：{path.name}")
    matte = item.get("matte", default_matte)
    if not re.fullmatch("#[0-9a-fA-F]{6}", matte):
        raise ValueError("matte 使用 #RRGGBB")
    stage = item.get("stage", "standard")
    if stage not in ("standard", "tall"):
        raise ValueError("stage 使用 standard 或 tall")
    audio = any(stream["codec_type"] == "audio" for stream in media["streams"])
    title, footer, highlight = scene_text(item)
    return Scene(path, start, frames, audio, title, footer, highlight, stage == "tall", matte)

@lru_cache
def font(size, weight):
    face = ImageFont.truetype(str(FONT_PATH), size)
    face.set_variation_by_axes([weight])
    return face

def centered(draw, value, x, y, size, minimum, weight, color, width):
    while draw.textlength(value, font=font(size, weight)) > width and size > minimum:
        size -= 1
    if draw.textlength(value, font=font(size, weight)) > width:
        raise ValueError(f"文字太长，请缩短：{value}")
    draw.text((x, y), value, font=font(size, weight), fill=color, anchor="mm")

def panel(scene):
    if scene.tall:
        return 350, 1198
    return 401, 1146

def draw_footer(draw, scene, divider, accent):
    if len(scene.footer) == 2:
        draw.line((540, divider, 540, BOTTOM), fill=RULE, width=2)
    for index, column in enumerate(scene.footer):
        x = (314, 766)[index] if len(scene.footer) == 2 else 540
        available = 404 if len(scene.footer) == 2 else 854
        center = (divider + BOTTOM) // 2
        spacing = min(51, (BOTTOM - divider - 14) / (len(column) + .1))
        for row, text in enumerate(column):
            y = round(center + (row - (len(column) - 1) / 2) * spacing)
            key = text == scene.highlight
            centered(draw, text, x, y, 48 if key else 36, 28,
                     600 if key else 300, accent if key else INK, available)

def write_card(path, scene, tab, accent):
    image = Image.new("RGB", (WIDTH, HEIGHT), "#ffffff")
    draw = ImageDraw.Draw(image)
    if tab:
        tab_width = math.ceil(draw.textlength(tab, font=font(24, 300))) + 48
        if tab_width > RIGHT:
            raise ValueError("栏目签太长")
        draw.rectangle((0, 0, tab_width, 66), outline=RULE, width=2)
        centered(draw, tab, tab_width // 2, 32, 24, 24, 300, INK, tab_width - 24)
    positions = (211,) if len(scene.title) == 1 else ((142, 264) if scene.tall else (158, 285))
    for value, y in zip(scene.title, positions):
        centered(draw, value, 540, y, 104, 90, 400 if value == scene.highlight else 300,
                 accent if value == scene.highlight else INK, 904)
    top, divider = panel(scene)
    bottom = BOTTOM if any(scene.footer) else divider
    draw.rectangle((LEFT, top, RIGHT, bottom), outline=RULE, width=2)
    draw.rectangle((LEFT + 2, top + 2, RIGHT - 2, divider - 1), fill=scene.matte)
    if any(scene.footer):
        draw.line((LEFT, divider, RIGHT, divider), fill=RULE, width=2)
        draw_footer(draw, scene, divider, accent)
    image.save(path)

def overlay(scene, movie):
    top, divider = panel(scene)
    width, height = RIGHT - LEFT - 4, divider - top - 3
    pacing = ",fps=30,tpad=stop_mode=clone:stop_duration=0.15" if movie else ""
    return (f"[1:V:0]setpts=PTS-STARTPTS,scale=w='max(2,trunc(iw*sar/2)*2)':h=ih,setsar=1,"
            f"scale={width}:{height}:force_original_aspect_ratio=decrease:force_divisible_by=2,"
            f"format=rgba{pacing}[subject];"
            f"[0:v][subject]overlay=x='(W-w)/2':y='{top + 2}+({height}-h)/2':"
            "shortest=1:format=auto[video]")

def render_segment(directory, index, scene, tab, accent):
    card = directory / f"card-{index}.png"
    clip = directory / f"scene-{index}.mkv"
    write_card(card, scene, tab, accent)
    inputs = ["-loop", 1, "-framerate", FPS, "-i", card, "-ss", f"{scene.start:.6f}", "-i", scene.video]
    if not scene.has_audio:
        inputs.extend(("-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=48000"))
    audio = "1:a:0" if scene.has_audio else "2:a:0"
    length = f"{scene.duration:.6f}"
    treatment = (overlay(scene, True) + f";[{audio}]aresample=48000:async=1:first_pts=0,"
                 f"aformat=channel_layouts=stereo,apad,atrim=duration={length}[audio]")
    run(*inputs, "-filter_complex_threads", 1, "-filter_complex", treatment,
        "-map", "[video]", "-map", "[audio]", "-t", length, "-frames:v", scene.frames,
        "-c:v", "libx264", "-threads", 4, "-preset", "veryfast", "-crf", 18,
        "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", clip)
    return clip

def soundtrack(plan, base, total):
    if "soundtrack" not in plan:
        return None
    path = find_media(base, plan["soundtrack"])
    media = inspect(path)
    tracks = [track for track in media["streams"] if track["codec_type"] == "audio"]
    if not tracks:
        raise ValueError("soundtrack 需要包含音轨")
    duration = tracks[0].get("duration")
    if not duration or duration == "N/A":
        duration = media.get("format", {}).get("duration")
    if duration and duration != "N/A" and float(duration) > total + 0.15:
        raise ValueError("整轨配音比视频长，请延长镜头或先整理音轨")
    return path

def join_segments(directory, clips, scenes, custom_sound):
    playlist = directory / "scenes.ffconcat"
    playlist.write_text("ffconcat version 1.0\n" + "".join(
        f"file '{clip.name}'\nduration {scene.duration:.6f}\n"
        for clip, scene in zip(clips, scenes, strict=True)), encoding="ascii")
    total = sum(scene.frames for scene in scenes) / FPS
    args = ["-f", "concat", "-safe", 1, "-i", playlist]
    if custom_sound:
        args.extend(("-i", custom_sound))
    audio_index = 1 if custom_sound else 0
    run(*args, "-map", "0:v:0", "-map", f"{audio_index}:a:0", "-c:v", "copy",
        "-af", "aresample=48000:async=1:first_pts=0,apad", "-c:a", "aac", "-b:a", "160k",
        "-t", f"{total:.6f}", "-movflags", "+faststart", directory / "video.mp4")

def cover_settings(plan, scenes):
    settings = plan.get("cover", {})
    number = settings.get("scene", 1)
    if type(number) is not int or not 1 <= number <= len(scenes):
        raise ValueError("cover.scene 使用从 1 开始的镜头序号")
    scene = scenes[number - 1]
    offset = seconds(settings.get("at", min(1.0, scene.duration / 2)))
    if offset >= scene.duration:
        raise ValueError("封面取帧时间需要在选中的镜头内")
    if "title" in settings:
        title, footer, highlight = scene_text(settings)
        scene = replace(scene, title=title, footer=footer, highlight=highlight)
    return scene, offset

def render_cover(directory, scene, offset, tab, accent):
    card = directory / "cover-layer.png"
    write_card(card, scene, tab, accent)
    frame = directory / "cover-source.png"
    run("-ss", f"{scene.start + offset:.6f}", "-i", scene.video, "-map", "0:V:0",
        "-frames:v", 1, "-pix_fmt", "rgba", "-threads", 1, frame)
    run("-i", card, "-i", frame,
        "-filter_complex_threads", 1, "-filter_complex", overlay(scene, False),
        "-map", "[video]", "-frames:v", 1, "-threads", 1, directory / "cover.png")

def build(manifest, output):
    for executable in ("ffmpeg", "ffprobe"):
        if not shutil.which(executable):
            raise ValueError(f"未找到 {executable}，请配置 FFmpeg")
    plan = json.loads(manifest.read_text(encoding="utf-8-sig"))
    accent = ACCENTS[plan.get("accent", "blue")]
    tab = plan.get("tab", "")
    scenes = [parse_scene(manifest.parent, item, plan.get("matte", "#ffffff")) for item in plan["scenes"]]
    if not scenes:
        raise ValueError("至少需要一个镜头")
    cover, offset = cover_settings(plan, scenes)
    total = sum(scene.frames for scene in scenes) / FPS
    custom_sound = soundtrack(plan, manifest.parent, total)
    filenames = ("video.mp4", "cover.png")
    output.mkdir(parents=True, exist_ok=True)
    if any((output / name).exists() for name in filenames):
        raise ValueError("输出目录已有同名文件，请指定新版目录")
    with TemporaryDirectory(prefix="video-card-", dir=output) as temporary:
        directory = Path(temporary)
        clips = [render_segment(directory, index, scene, tab, accent)
                 for index, scene in enumerate(scenes, start=1)]
        join_segments(directory, clips, scenes, custom_sound)
        render_cover(directory, cover, offset, tab, accent)
        for name in filenames:
            target = output / name
            with target.open("xb") as writer, (directory / name).open("rb") as reader:
                shutil.copyfileobj(reader, writer)
    print(f"{output} | {WIDTH}×{HEIGHT} | {total:.3f}s")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path, help="视频卡片 JSON")
    parser.add_argument("--out", required=True, type=Path, help="新版成片和封面的目录")
    args = parser.parse_args()
    try:
        build(args.manifest.resolve(), args.out.resolve())
    except (ValueError, TypeError, KeyError, OSError, subprocess.SubprocessError) as exc:
        parser.exit(2, f"导出失败：{exc}\n")

if __name__ == "__main__":
    main()
