# Short 02 (LF01 level 3): light local animation of the REAL LF01 images (inputs already cropped, no outpainting).
# Windows, Comfy Desktop API on 127.0.0.1:8199 (same server as tools/short_l4). Wan 2.2 TI2V 5B + FastWan LoRA, 3 steps.
# Usage:  python anim_l3.py            -> runs every job of lf01\short_l3\anim_jobs.json not done yet
#         python anim_l3.py 3-07 3-22  -> only these ids (re-run)
# Output: lf01\short_l3\anim_raw\<id>\0000.png ... (24 fps) + lf01\short_l3\anim_raw\log.jsonl
import json, os, shutil, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "short_l4"))
import comfy
L3 = r"C:\Users\Ali-a\Desktop\Kozen\lf01\short_l3"
NEG = ("3d render, realistic photo, morphing, melting, distorted face, changing face, extra arms, extra hands, extra fingers, deformed hands, "
       "two monocles, text, subtitles, watermark, blurry, flicker, scene cut, camera shake, zoom, fast motion")
def graph(j):
    name = "kozen_l3_" + j["id"] + ".png"
    comfy.to_input(os.path.join(L3, "anim_in", j["id"] + ".png"), name)
    return {
        "1": {"class_type": "UNETLoader", "inputs": {"unet_name": "wan2.2_ti2v_5B_from_wan2gp_fp16.safetensors", "weight_dtype": "default"}},
        "2": {"class_type": "LoraLoaderModelOnly", "inputs": {"model": ["1", 0], "lora_name": "Wan2_2_5B_FastWanFullAttn_lora_rank_128_bf16.safetensors", "strength_model": 1.0}},
        "3": {"class_type": "ModelSamplingSD3", "inputs": {"model": ["2", 0], "shift": 3.0}},
        "4": {"class_type": "CLIPLoader", "inputs": {"clip_name": "umt5_xxl_from_wan2gp_bf16.safetensors", "type": "wan", "device": "default"}},
        "5": {"class_type": "VAELoader", "inputs": {"vae_name": "Wan2.2_VAE.safetensors"}},
        "6": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["4", 0], "text": j["prompt"]}},
        "7": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["4", 0], "text": NEG}},
        "8": {"class_type": "LoadImage", "inputs": {"image": name}},
        "9": {"class_type": "Wan22ImageToVideoLatent", "inputs": {"vae": ["5", 0], "width": j["w"], "height": j["h"], "length": j["frames"], "batch_size": 1, "start_image": ["8", 0]}},
        "10": {"class_type": "KSampler", "inputs": {"model": ["3", 0], "positive": ["6", 0], "negative": ["7", 0], "latent_image": ["9", 0],
               "seed": j["seed"], "steps": 3, "cfg": 1.0, "sampler_name": "euler", "scheduler": "simple", "denoise": 1.0}},
        "11": {"class_type": "VAEDecodeTiled", "inputs": {"samples": ["10", 0], "vae": ["5", 0], "tile_size": 512, "overlap": 64, "temporal_size": 64, "temporal_overlap": 8}},
        "12": {"class_type": "SaveImage", "inputs": {"images": ["11", 0], "filename_prefix": "kozen_l3_raw/" + j["id"]}},
    }
def main():
    jobs = json.load(open(os.path.join(L3, "anim_jobs.json")))
    only = set(sys.argv[1:])
    comfy.wait_server(); vr = comfy.Vram()
    for j in jobs:
        dst = os.path.join(L3, "anim_raw", j["id"])
        if only and j["id"] not in only: continue
        if not only and os.path.exists(os.path.join(dst, "done.txt")): continue
        t0 = time.time(); outs = comfy.run(graph(j)); dt = time.time() - t0
        os.makedirs(dst, exist_ok=True)
        for i, it in enumerate(outs["12"]["images"]):
            shutil.move(comfy.out_file(it), os.path.join(dst, f"{i:04d}.png"))
        open(os.path.join(dst, "done.txt"), "w").write(str(round(dt, 1)))
        rec = {"id": j["id"], "w": j["w"], "h": j["h"], "frames": j["frames"], "wall_s": round(dt, 1), "peak_vram_mb": vr.peak(t0)}
        open(os.path.join(L3, "anim_raw", "log.jsonl"), "a").write(json.dumps(rec) + "\n"); print(json.dumps(rec), flush=True)
if __name__ == "__main__":
    main()
