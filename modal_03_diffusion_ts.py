import subprocess

import modal


app = modal.App("diffusion-ts-smoke")

image = (
    modal.Image.debian_slim(python_version="3.10")
    .apt_install("git")
    .pip_install("uv")
    .run_commands(
        "git clone https://github.com/Y-debug-sys/Diffusion-TS.git /opt/Diffusion-TS"
    )
    .run_commands(
        "cd /opt/Diffusion-TS && uv pip install --system -r requirements.txt"
    )
)


@app.function(image=image, timeout=1800)
def smoke():
    subprocess.run(
        ["python", "main.py", "--help"],
        cwd="/opt/Diffusion-TS",
        check=True,
    )


@app.local_entrypoint()
def main():
    smoke.remote()
