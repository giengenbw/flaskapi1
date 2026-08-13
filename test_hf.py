import ssl

ssl._create_default_https_context = ssl._create_unverified_context

from huggingface_hub import hf_hub_download

file = hf_hub_download(
    repo_id="Qwen/Qwen3-8B",
    filename="config.json"
)

print(file)