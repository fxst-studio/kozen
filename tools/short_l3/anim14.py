# Light local animation, high-fidelity variant: Wan 2.2 I2V 14B (GGUF Q4) + lightx2v 4 steps, FIRST frame = LAST frame = the real LF01 image,
# so the shot starts and ends exactly on the approved drawing and only moves a little in between (no drift of faces).
# Usage: python anim14.py <short_dir: short_l3|short_l4> <id> [<id> ...]     (16 fps output, 576x1024 portrait or 1024x576 landscape)
# Output: lf01\<short_dir>\anim_raw14\<id>\0000.png ... + done.txt + log.jsonl
import json, os, shutil, sys, time
from PIL import Image
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "short_l4"))
import comfy
NEG = ("3d render, realistic photo, morphing, melting, distorted face, changing face, extra arms, extra hands, extra fingers, deformed hands, "
       "two monocles, text, subtitles, watermark, blurry, flicker, scene cut, camera shake, zoom, fast motion")
def prep(d, j):
    src = Image.open(os.path.join(d, "anim_in", j["id"] + ".png")).convert("RGB")
    w, h = (576, 1024) if src.height > src.width else (1024, 576)
    sc = max(w / src.width, h / src.height); im = src.resize((round(src.width * sc), round(src.height * sc)), Image.LANCZOS)
    l, t = (im.width - w) // 2, (im.height - h) // 2; im = im.crop((l, t, l + w, t + h))
    name = "kozen14_" + os.path.basename(d) + "_" + j["id"] + ".png"; im.save(os.path.join(comfy.COMFY, "input", name)); return name, w, h
def graph(d, j):
    name, w, h = prep(d, j)
    n = int(round(j["frames"] / 24 * 16)); n = max(33, n + (-(n - 1)) % 4)
    return n, w, h, {
        "1": {"class_type": "UnetLoaderGGUF", "inputs": {"unet_name": "Wan2.2-I2V-A14B-HighNoise-Q4_K_M.gguf"}},
        "2": {"class_type": "UnetLoaderGGUF", "inputs": {"unet_name": "Wan2.2-I2V-A14B-LowNoise-Q4_K_M.gguf"}},
        "3": {"class_type": "LoraLoaderModelOnly", "inputs": {"model": ["1", 0], "lora_name": "wan22_i2v_lightx2v_4steps_seko_v1_high_noise.safetensors", "strength_model": 1.0}},
        "4": {"class_type": "LoraLoaderModelOnly", "inputs": {"model": ["2", 0], "lora_name": "wan22_i2v_lightx2v_4steps_seko_v1_low_noise.safetensors", "strength_model": 1.0}},
        "5": {"class_type": "ModelSamplingSD3", "inputs": {"model": ["3", 0], "shift": 5.0}},
        "6": {"class_type": "ModelSamplingSD3", "inputs": {"model": ["4", 0], "shift": 5.0}},
        "7": {"class_type": "CLIPLoader", "inputs": {"clip_name": "umt5_xxl_from_wan2gp_bf16.safetensors", "type": "wan", "device": "default"}},
        "8": {"class_type": "VAELoader", "inputs": {"vae_name": "wan_2.1_vae.safetensors"}},
        "9": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["7", 0], "text": j["prompt"]}},
        "10": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["7", 0], "text": NEG}},
        "11": {"class_type": "LoadImage", "inputs": {"image": name}},
        "13": {"class_type": "WanFirstLastFrameToVideo", "inputs": {"positive": ["9", 0], "negative": ["10", 0], "vae": ["8", 0],
               "width": w, "height": h, "length": n, "batch_size": 1, "start_image": ["11", 0], "end_image": ["11", 0]}},
        "14": {"class_type": "KSamplerAdvanced", "inputs": {"model": ["5", 0], "add_noise": "enable", "noise_seed": j["seed"], "steps": 4, "cfg": 1.0,
               "sampler_name": "euler", "scheduler": "simple", "positive": ["13", 0], "negative": ["13", 1], "latent_image": ["13", 2],
               "start_at_step": 0, "end_at_step": 2, "return_with_leftover_noise": "enable"}},
        "15": {"class_type": "KSamplerAdvanced", "inputs": {"model": ["6", 0], "add_noise": "disable", "noise_seed": j["seed"], "steps": 4, "cfg": 1.0,
               "sampler_name": "euler", "scheduler": "simple", "positive": ["13", 0], "negative": ["13", 1], "latent_image": ["14", 0],
               "start_at_step": 2, "end_at_step": 10000, "return_with_leftover_noise": "disable"}},
        "16": {"class_type": "VAEDecodeTiled", "inputs": {"samples": ["15", 0], "vae": ["8", 0], "tile_size": 512, "overlap": 64, "temporal_size": 64, "temporal_overlap": 8}},
        "17": {"class_type": "SaveImage", "inputs": {"images": ["16", 0], "filename_prefix": "kozen14_raw/" + j["id"]}},
    }
def main():
    d = os.path.join(r"C:\Users\Ali-a\Desktop\Kozen\lf01", sys.argv[1]); ids = sys.argv[2:]
    jobs = {j["id"]: j for j in json.load(open(os.path.join(d, "anim_jobs.json")))}
    comfy.wait_server(); vr = comfy.Vram()
    for i in ids:
        j = jobs[i]; n, w, h, g = graph(d, j)
        t0 = time.time(); outs = comfy.run(g); dt = time.time() - t0
        dst = os.path.join(d, "anim_raw14", i); os.makedirs(dst, exist_ok=True)
        for k, it in enumerate(outs["17"]["images"]): shutil.move(comfy.out_file(it), os.path.join(dst, f"{k:04d}.png"))
        open(os.path.join(dst, "done.txt"), "w").write(str(round(dt, 1)))
        rec = {"id": i, "w": w, "h": h, "frames": n, "fps": 16, "wall_s": round(dt, 1), "peak_vram_mb": vr.peak(t0)}
        open(os.path.join(d, "anim_raw14", "log.jsonl"), "a").write(json.dumps(rec) + "\n"); print(json.dumps(rec), flush=True)
if __name__ == "__main__":
    main()
